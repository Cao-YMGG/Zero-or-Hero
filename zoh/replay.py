"""Black-box replay of the live bot (owner, 2026-11-30: "build a black-box test environment").

The live loop (zoh/bot.py main) runs unchanged against a fake broker and a recorded or synthetic market day, on a
simulated clock, with every journal write sent to a sandbox folder. Only its inputs (market data, config, the bias
files, the journal it starts from) and its outputs (orders sent to the broker, trades.csv, exits.csv, ledgers.json,
state.json, the log) are looked at: nothing inside the bot is called directly.

Two kinds of day:
  synthetic  `synthetic_day()` builds minute bars from price paths and prices every option with Black-Scholes;
             tests/test_replay.py uses it for scenarios with a known right answer (no network, runs in unittest).
  recorded   `python -m zoh.replay --record 2026-11-24` saves a real day (SIP minute bars, option minute bars,
             daily history; needs Alpaca keys) to journal/replay/<day>.json.gz; `--run 2026-11-24` replays it and
             compares the bot's trades with what trades.csv recorded that day.

Fill model (the limit of the box): an option's quote is its last minute print plus and minus a half spread
(`Market.half_spread`, default 2% of the price for SPY/QQQ/IWM and 5% for single stocks, at least a cent). A limit buy
fills when that ask is at or under the limit; a market sell fills at the bid and is refused when there is no bid, as
Alpaca refuses it; a penny limit sell fills only against a bid of at least a cent.
"""
import argparse
import contextlib
import csv
import gzip
import json
import shutil
import sys
import tempfile
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

from . import bot, journal, ledgers
from .alpaca import AlpacaError
from .strategy import ET, bs_price, parse_occ

INDEX = {"SPY", "QQQ", "IWM"}
Y = 252 * 390


def iso(t):
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_t(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


class Clock:
    """Simulated wall clock: bot.now_et(), systime.time() and systime.sleep() all read and move it."""

    def __init__(self, start):
        self.now = start

    def now_et(self):
        return self.now.astimezone(ET)

    def time(self):
        return self.now.timestamp()

    def sleep(self, seconds):
        self.now = self.now + timedelta(seconds=max(0.0, float(seconds)))


class Market:
    """One day of data. stock / options: {symbol: [{"t", "o", "h", "l", "c", "v"}]} minute bars (t in UTC, ISO "Z");
    daily: {symbol: [daily bars]} before and including the day; session: {"date", "open", "close"} or None (closed)."""

    def __init__(self, day, stock, options, daily, session=None, spreads=None):
        self.day = day
        self.stock, self.options, self.daily = stock, options, daily
        self.session = session if session is not None else {"date": day.isoformat(), "open": "09:30", "close": "16:00"}
        self.spreads = spreads or {}
        self._t = {s: [parse_t(b["t"]) for b in bars] for s, bars in {**stock, **options}.items()}

    def half_spread(self, symbol, price):
        root = parse_occ(symbol)[0] if len(symbol) > 15 else symbol
        frac = self.spreads.get(root, 0.02 if root in INDEX else 0.05)
        return max(0.01, round(price * frac, 2))

    def closed(self, symbol, now):
        """Bars of `symbol` that have finished by `now` (a bar stamped t covers t to t+1 minute)."""
        bars = self.stock.get(symbol) or self.options.get(symbol) or []
        times = self._t.get(symbol, [])
        return [b for b, t in zip(bars, times) if t + timedelta(minutes=1) <= now]

    def quote(self, symbol, now):
        """{"ap", "bp", "t", "last", "last_t"} from the last closed print, or None before the first print."""
        done = self.closed(symbol, now)
        if not done:
            return None
        last = done[-1]
        px = last["c"]
        hs = self.half_spread(symbol, px)
        return {"ap": round(px + hs, 2), "bp": round(max(0.0, px - hs), 2), "t": last["t"], "last": px,
                "last_t": last["t"]}

    def to_json(self):
        return {"day": self.day.isoformat(), "stock": self.stock, "options": self.options, "daily": self.daily,
                "session": self.session, "spreads": self.spreads}

    @classmethod
    def from_json(cls, d):
        return cls(date.fromisoformat(d["day"]), d["stock"], d["options"], d["daily"], d.get("session"),
                   d.get("spreads"))


class ReplayAlpaca:
    """The subset of zoh.alpaca.Alpaca the bot uses, answered from a Market on a Clock."""

    def __init__(self, market, clock, equity=10000.0):
        self.m, self.clock = market, clock
        self.cash = float(equity)
        self.start_equity = float(equity)
        self.held = {}          # option symbol -> contracts
        self.book = []          # every order, in submission order
        self._next = 1

    # --- trading ---
    def calendar(self, start, end):
        s = self.m.session
        return [s] if s and start.isoformat() <= s["date"] <= end.isoformat() else []

    def clock_status(self):
        return {"is_open": True}

    def account(self):
        value = 0.0
        for sym, qty in self.held.items():
            q = self.m.quote(sym, self.clock.now)
            value += qty * 100 * ((q or {}).get("bp") or 0.0)
        eq = self.cash + value
        return {"equity": f"{eq:.2f}", "last_equity": f"{self.start_equity:.2f}", "cash": f"{self.cash:.2f}"}

    def positions(self):
        return [{"symbol": s, "qty": str(q), "asset_class": "us_option"} for s, q in self.held.items() if q]

    def submit_order(self, **order):
        sym, side, kind = order["symbol"], order["side"], order["type"]
        qty = int(float(order["qty"]))
        if side == "sell" and kind == "market":
            q = self.m.quote(sym, self.clock.now)
            if not q or q["bp"] <= 0:
                raise AlpacaError(403, '{"message":"no available quote for the symbol; reenter with a limit"}')
        o = {"id": f"r{self._next}", "symbol": sym, "side": side, "type": kind, "qty": str(qty),
             "limit_price": order.get("limit_price"), "status": "new", "filled_qty": "0", "filled_avg_price": None,
             "submitted_at": iso(self.clock.now), "client_order_id": order.get("client_order_id")}
        self._next += 1
        self.book.append(o)
        self._try_fill(o)
        return dict(o)

    def _try_fill(self, o):
        if o["status"] != "new":
            return
        q = self.m.quote(o["symbol"], self.clock.now)
        if not q:
            return
        qty = int(o["qty"])
        if o["side"] == "buy":
            limit = float(o["limit_price"]) if o["limit_price"] is not None else None
            if limit is not None and q["ap"] > limit + 1e-9:
                return
            price = q["ap"]
            self.cash -= price * 100 * qty
            self.held[o["symbol"]] = self.held.get(o["symbol"], 0) + qty
        else:
            if q["bp"] <= 0:
                return
            limit = float(o["limit_price"]) if o["limit_price"] is not None else None
            if limit is not None and q["bp"] < limit - 1e-9:
                return
            price = q["bp"]
            qty = min(qty, self.held.get(o["symbol"], 0))
            if qty <= 0:
                o["status"] = "rejected"
                return
            self.cash += price * 100 * qty
            self.held[o["symbol"]] -= qty
        o.update(status="filled", filled_qty=str(qty), filled_avg_price=f"{price:.2f}", filled_at=iso(self.clock.now))

    def get_order(self, order_id):
        o = next(x for x in self.book if x["id"] == order_id)
        self._try_fill(o)
        return dict(o)

    def cancel_order(self, order_id):
        o = next(x for x in self.book if x["id"] == order_id)
        if o["status"] == "new":
            o["status"] = "canceled"

    def orders(self, after, status="closed", limit=100):
        return [dict(o) for o in reversed(self.book) if parse_t(o["submitted_at"]) >= after][:limit]

    # --- market data ---
    def stock_bars(self, symbol, start, end, timeframe="1Min", feed="iex", adjustment="raw"):
        if timeframe == "1Day":
            return [b for b in self.m.daily.get(symbol, [])
                    if start <= parse_t(b["t"]) < end and parse_t(b["t"]).astimezone(ET).date() <= self.clock.now_et().date()]
        stop = min(end, self.clock.now)
        return [b for b in self.m.closed(symbol, stop) if parse_t(b["t"]) >= start]

    def daily_bars_multi(self, symbols, start, end, feed="sip"):
        s = datetime.combine(start, time(), ET) if isinstance(start, date) and not isinstance(start, datetime) else start
        e = datetime.combine(end, time(), ET) if isinstance(end, date) and not isinstance(end, datetime) else end
        return {sym: self.stock_bars(sym, s, e, "1Day") for sym in symbols if sym in self.m.daily}

    def news(self, *a, **k):
        return []

    def _snap(self, sym):
        q = self.m.quote(sym, self.clock.now)
        if not q:
            return None
        return {"latestQuote": {"ap": q["ap"], "bp": q["bp"], "t": q["t"]},
                "latestTrade": {"p": q["last"], "t": q["last_t"]}}

    def option_chain(self, underlying, expiration, kind, strike_gte=None, strike_lte=None):
        out = {}
        exp = f"{expiration:%y%m%d}"
        want = "C" if kind == "call" else "P"
        for sym in self.m.options:
            root, e, k, strike = parse_occ(sym)
            if root != underlying or e != exp or (k[0].upper() if k else "") != want:
                continue
            if (strike_gte is not None and strike < strike_gte) or (strike_lte is not None and strike > strike_lte):
                continue
            snap = self._snap(sym)
            if snap:
                out[sym] = snap
        return out

    def option_snapshots(self, symbols):
        return {s: snap for s in symbols if (snap := self._snap(s))}


# --- the sandbox --------------------------------------------------------------------------------------------------

SANDBOXED = {"TRADES_PATH": "trades.csv", "EQUITY_PATH": "equity.csv", "STATE_PATH": "state.json",
             "LEDGER_PATH": "ledger.json", "EXITS_PATH": "exits.csv", "UNFILLED_PATH": "unfilled.csv"}


@contextlib.contextmanager
def sandbox(seed=None, before=None):
    """Point every journal write at a temporary folder. `seed`: a journal folder to copy trades.csv, ledger.json and
    ledgers.json from (trade rows dated `before` or later are dropped, so a past day starts from the state it had)."""
    tmp = Path(tempfile.mkdtemp(prefix="zoh-replay-"))
    saved = {k: getattr(journal, k) for k in SANDBOXED}
    saved_l = (ledgers.PATH, ledgers.EQUITY_PATH, journal.JOURNAL_DIR)
    try:
        for k, name in SANDBOXED.items():
            setattr(journal, k, tmp / name)
        journal.JOURNAL_DIR = tmp
        ledgers.PATH, ledgers.EQUITY_PATH = tmp / "ledgers.json", tmp / "ledger_equity.csv"
        if seed:
            seed = Path(seed)
            if (seed / "trades.csv").exists():
                rows = read_csv(seed / "trades.csv")
                keep = [r for r in rows if not before or r["date"] < before]
                with open(tmp / "trades.csv", "w", newline="") as f:
                    w = csv.DictWriter(f, fieldnames=journal.TRADE_FIELDS)
                    w.writeheader()
                    w.writerows({k: r.get(k, "") for k in journal.TRADE_FIELDS} for r in keep)
            for name in ("ledger.json", "ledgers.json"):
                if (seed / name).exists():
                    shutil.copy(seed / name, tmp / name)
            if before:
                rewind(tmp, [r for r in read_csv(seed / "trades.csv") if r["date"] >= before])
        yield tmp
    finally:
        for k, v in saved.items():
            setattr(journal, k, v)
        ledgers.PATH, ledgers.EQUITY_PATH, journal.JOURNAL_DIR = saved_l
        shutil.rmtree(tmp, ignore_errors=True)


def rewind(folder, later):
    """Take the real trades dated on or after the replayed day back out of ledgers.json (realized, real_trades)
    and out of the main ledger's anchor, so a past day starts from the balances it had that morning (11-24 was
    replayed on a $238 ledger and bought the 726 call; that morning the ledger held $410 and bought the 724).
    Assumes no ledger died and restarted since then."""
    path = folder / "ledgers.json"
    book = json.loads(path.read_text()) if path.exists() else {}
    shift = 0.0
    for r in later:
        if r["mode"] != "real" or r["variant"] not in book:
            continue
        pnl = float(r["pnl"] or 0)
        book[r["variant"]]["realized"] = round(book[r["variant"]].get("realized", 0.0) - pnl, 2)
        book[r["variant"]]["real_trades"] = max(0, book[r["variant"]].get("real_trades", 0) - 1)
        shift += pnl
    if book:
        path.write_text(json.dumps(book, indent=2) + "\n")
    main = folder / "ledger.json"
    if main.exists() and shift:
        led = json.loads(main.read_text())
        led["anchor"] = round(led["anchor"] - shift, 2)
        main.write_text(json.dumps(led, indent=2) + "\n")


def read_csv(path):
    if not path.exists():
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def run_day(market, config=None, bias=None, intraday=None, seed=None, equity=10000.0, dry_run=False,
            start="09:25"):
    """Run bot.main() over one day. Returns {"orders", "trades", "exits", "ledgers", "ledger_equity", "state",
    "log", "account"}: the box's outputs only."""
    clock = Clock(datetime.combine(market.day, datetime.strptime(start, "%H:%M").time(), ET))
    api = ReplayAlpaca(market, clock, equity)
    logs = []

    def fake_bias(day, path=None, refresh=False):
        if path is None or "intraday" not in str(path):
            return bias
        if not intraday:
            return None
        hhmm = clock.now_et().strftime("%H:%M")
        return {**intraday, "picks": [p for p in intraday.get("picks") or [] if p.get("time", "00:00") <= hhmm]}

    patches = {"Alpaca": lambda *a, **k: api, "now_et": clock.now_et, "systime": clock, "fetch_bias": fake_bias,
               "log": lambda msg: logs.append(f"[{clock.now_et():%H:%M:%S}] {msg}")}
    saved = {k: getattr(bot, k) for k in patches}
    saved_cfg, saved_argv = journal.load_config, sys.argv
    with sandbox(seed, before=market.day.isoformat()) as tmp:
        try:
            for k, v in patches.items():
                setattr(bot, k, v)
            if config is not None:
                journal.load_config = lambda: json.loads(json.dumps(config))
            sys.argv = ["zoh.bot"] + (["--dry-run"] if dry_run else [])
            bot.main()
        finally:
            for k, v in saved.items():
                setattr(bot, k, v)
            journal.load_config, sys.argv = saved_cfg, saved_argv
        out = {"orders": [dict(o) for o in api.book], "trades": read_csv(tmp / "trades.csv"),
               "exits": read_csv(tmp / "exits.csv"), "ledger_equity": read_csv(tmp / "ledger_equity.csv"),
               "ledgers": json.loads((tmp / "ledgers.json").read_text()) if (tmp / "ledgers.json").exists() else {},
               "state": json.loads((tmp / "state.json").read_text()) if (tmp / "state.json").exists() else None,
               "log": logs, "account": api.account(), "held": {s: q for s, q in api.held.items() if q}}
    out["trades"] = [r for r in out["trades"] if r["date"] == market.day.isoformat()]
    return out


# --- synthetic days -----------------------------------------------------------------------------------------------

def minutes(day, close="16:00"):
    t = datetime.combine(day, time(9, 30), ET)
    end = datetime.combine(day, datetime.strptime(close, "%H:%M").time(), ET)
    out = []
    while t < end:
        out.append(t)
        t += timedelta(minutes=1)
    return out


def path_bars(day, points, close="16:00"):
    """Minute bars along a piecewise-linear price path. points: [("09:30", 100.0), ("10:00", 101.0), ...]."""
    pts = [(datetime.combine(day, datetime.strptime(h, "%H:%M").time(), ET), p) for h, p in points]
    bars = []
    for t in minutes(day, close):
        for (t0, p0), (t1, p1) in zip(pts, pts[1:]):
            if t0 <= t <= t1:
                px = p0 + (p1 - p0) * ((t - t0).total_seconds() / max(1.0, (t1 - t0).total_seconds()))
                break
        else:
            px = pts[-1][1] if t > pts[-1][0] else pts[0][1]
        bars.append({"t": iso(t), "o": round(px, 2), "h": round(px * 1.0005, 2), "l": round(px * 0.9995, 2),
                     "c": round(px, 2), "v": 1000})
    return bars


def daily_history(day, closes):
    """Daily bars for the sessions before `day`, oldest first, one per weekday (closes[-1] = the previous close)."""
    out, d = [], day
    for c in reversed(closes):
        d -= timedelta(days=1)
        while d.weekday() >= 5:
            d -= timedelta(days=1)
        out.append({"t": iso(datetime.combine(d, time(0), ET)), "o": c, "h": c, "l": c, "c": c, "v": 1})
    return list(reversed(out))


def option_bars(day, stock_bars, root, expiry, strikes, iv=0.25, kinds=("call", "put")):
    """{occ: minute bars} priced with Black-Scholes on the stock's closes; time runs to 16:00 on the expiry day."""
    out = {}
    days_after = sum(1 for i in range((expiry - day).days) if (day + timedelta(days=i + 1)).weekday() < 5)
    for k in strikes:
        for kind in kinds:
            sym = f"{root}{expiry:%y%m%d}{'C' if kind == 'call' else 'P'}{int(round(k * 1000)):08d}"
            bars = []
            for b in stock_bars:
                t = parse_t(b["t"]).astimezone(ET)
                left = (16 * 60 - (t.hour * 60 + t.minute + 1)) + 390 * days_after
                px = round(bs_price(b["c"], k, max(left, 0) / Y, iv, kind), 2)
                bars.append({"t": b["t"], "o": px, "h": px, "l": px, "c": px, "v": 10})
            out[sym] = bars
    return out


def synthetic_day(day, paths, prev_closes, options=None, iv=0.25, session=True, spreads=None):
    """paths: {symbol: [("HH:MM", price), ...]}; prev_closes: {symbol: [daily closes before day]};
    options: {root: (expiry, [strikes])}. session=False makes the day a market holiday."""
    stock = {s: path_bars(day, p) for s, p in paths.items()}
    daily = {s: daily_history(day, c) for s, c in prev_closes.items()}
    opts = {}
    for root, (expiry, strikes) in (options or {}).items():
        opts.update(option_bars(day, stock[root], root, expiry, strikes, iv))
    return Market(day, stock, opts, daily, None if session else {}, spreads)


# --- recorded days ------------------------------------------------------------------------------------------------

REPLAY_DIR = journal.ROOT / "journal" / "replay"


def record(api, day, symbols, strikes_pct=0.04):
    """Save a real day: SIP minute bars for `symbols`, 40 sessions of daily bars, and option minute bars for SPY's
    same-day chain and each stock's nearest expiry, strikes within `strikes_pct` of the open (calls and puts)."""
    from .realopt import strike_grid
    from .alpaca import DATA_URL
    t0, t1 = datetime.combine(day, time(9, 30), ET), datetime.combine(day, time(16, 0), ET)
    stock = {s: [b for b in api.stock_bars(s, t0, t1, "1Min", feed="sip")] for s in symbols}
    # SIP data younger than 15 minutes is refused on the free plan: end the daily request before that.
    end = min(datetime.combine(day + timedelta(days=1), time(), ET), datetime.now(ET) - timedelta(minutes=20))
    daily_raw = api.daily_bars_multi(symbols, datetime.combine(day - timedelta(days=70), time(), ET), end)
    daily = {s: [b for b in bars if parse_t(b["t"]).astimezone(ET).date() <= day] for s, bars in daily_raw.items()}
    options = {}
    for s in symbols:
        if not stock.get(s):
            continue
        spot = stock[s][0]["o"]
        grid = sorted(set(strike_grid(spot, "call", strikes_pct)) | set(strike_grid(spot, "put", strikes_pct)))
        for ahead in range(0, 5):
            exp = day + timedelta(days=ahead)
            syms = [f"{s}{exp:%y%m%d}{c}{int(round(k * 1000)):08d}" for k in grid for c in "CP"]
            got = {}
            for j in range(0, len(syms), 100):
                params = {"symbols": ",".join(syms[j:j + 100]), "timeframe": "1Min", "start": iso(t0), "end": iso(t1),
                          "limit": 10000}
                while True:
                    page = api._request("GET", f"{DATA_URL}/v1beta1/options/bars", params) or {}
                    for k, bars in (page.get("bars") or {}).items():
                        got.setdefault(k, []).extend(bars)
                    if not page.get("next_page_token"):
                        break
                    params["page_token"] = page["next_page_token"]
            if got:
                options.update(got)
                if s in INDEX or ahead > 0 or len(got) > 10:
                    break
    session = (api.calendar(day, day) or [None])[0]
    if session:
        session = {"date": session["date"], "open": session["open"], "close": session["close"]}
    return Market(day, stock, options, daily, session or {})


def save(market, path=None):
    path = Path(path or REPLAY_DIR / f"{market.day.isoformat()}.json.gz")
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt") as f:
        json.dump(market.to_json(), f)
    return path


def load(day_or_path):
    p = Path(day_or_path)
    if not p.exists():
        p = REPLAY_DIR / f"{day_or_path}.json.gz"
    with gzip.open(p, "rt") as f:
        return Market.from_json(json.load(f))


def day_symbols(config, day):
    """The symbols the bot could look at that day: the main underlying, every universe and fixed underlying, the
    cross assets, the real_when symbols, and the bias file's sniper and intraday picks."""
    syms = {config["underlying"], "SMH"}
    for v in config["variants"]:
        syms.update(v.get("universe") or [])
        if v.get("underlying"):
            syms.add(v["underlying"])
        if v.get("asset"):
            syms.add(v["asset"])
        if (v.get("real_when") or {}).get("symbol"):
            syms.add(v["real_when"]["symbol"])
    for p in (journal.bias_path(day), journal.intraday_path(day)):
        if p.exists():
            d = json.loads(p.read_text())
            if (d.get("sniper") or {}).get("symbol"):
                syms.add(d["sniper"]["symbol"])
            for pk in d.get("picks") or []:
                if pk.get("symbol"):
                    syms.add(pk["symbol"])
    return sorted(syms)


def compare(day, result):
    """The replayed trades against trades.csv for that day: one line per (variant, mode)."""
    live = [r for r in read_csv(journal.TRADES_PATH) if r["date"] == day]
    key = lambda r: (r["variant"], r["mode"])
    lines = []
    for k in sorted({key(r) for r in live} | {key(r) for r in result["trades"]}):
        a = [r for r in live if key(r) == k]
        b = [r for r in result["trades"] if key(r) == k]
        fmt = lambda rs: ", ".join(f"{r['contract']} {r['entry_price']}->{r['exit_price']} ({r['exit_reason']})"
                                   for r in rs) or "none"
        lines.append(f"{k[0]} {k[1]}: live {fmt(a)} | replay {fmt(b)}")
    return lines or ["no trades either way"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", help="save a real day (needs Alpaca keys)")
    ap.add_argument("--run", help="replay a saved day and compare with trades.csv")
    ap.add_argument("--equity", type=float, default=49051.16)
    args = ap.parse_args()
    config = journal.load_config()
    if args.record:
        from .alpaca import Alpaca
        day = date.fromisoformat(args.record)
        m = record(Alpaca(), day, day_symbols(config, day))
        print(f"saved {save(m)}: {len(m.stock)} stocks, {len(m.options)} option contracts")
    if args.run:
        day = date.fromisoformat(args.run)
        m = load(args.run)
        bias = json.loads(journal.bias_path(day).read_text()) if journal.bias_path(day).exists() else None
        intr = json.loads(journal.intraday_path(day).read_text()) if journal.intraday_path(day).exists() else None
        res = run_day(m, config=config, bias=bias, intraday=intr, seed=journal.JOURNAL_DIR, equity=args.equity)
        print(f"replay of {day}: {len(res['orders'])} orders, {len(res['trades'])} trade rows")
        for o in res["orders"]:
            print(f"  {o['submitted_at']} {o['side']} {o['qty']} {o['symbol']} {o['type']} {o['limit_price'] or ''} "
                  f"-> {o['status']} {o['filled_avg_price'] or ''}")
        print("\n".join(compare(day.isoformat(), res)))


if __name__ == "__main__":
    main()
