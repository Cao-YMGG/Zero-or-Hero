"""SUNDAY_TESTS 77: the oversold-ETF rule on real option prices, and whether a $500 ledger could hold it.

The stock rule (zoh/research/oversold.py, OVERSOLD.md): RSI(2) under 10 at the close with the close above its 200-day
average; out at the first close above the 5-day average or the tenth close. Here, on SPY, QQQ, SMH and XLK since
2024-02 (Alpaca option bars start then): at 15:50 on the signal day buy the call nearest 0.70 delta (delta from the
implied volatility of its own 15:50 price) on the first Friday 14 to 28 days out; sell it at the last trade of the
day that ends the stock trade. Costs 10% of the option price each way (and 5% as a bracket), at least $0.01.

Bar, written before the run (2026-11-19): positive without its best two over the last 3 months and over the whole
period, in rising and in falling months (SPY's one-month return the evening before), and as an account ahead of SPY
held over the same span. If it fails it stays an observation and is not run again.

    python -m zoh.research.oversold_options            # writes journal/research/OVERSOLD_OPTIONS.md and .json
"""
import json
import statistics as st
import sys
from datetime import date, datetime, time, timedelta, timezone

from .. import journal
from ..alpaca import DATA_URL, Alpaca, AlpacaError
from ..realopt import implied_vol, last_day, occ
from ..strategy import ET, bs_delta, parse_bar, regular_session
from .oversold import EXIT_AVG, LONG_AVG, MAX_DAYS, is_exit, is_signal

SYMBOLS = ["SPY", "QQQ", "SMH", "XLK"]
START = date(2024, 2, 1)
TARGET = 0.70
SLIPS = (0.10, 0.05)
ENTRY_AT = time(15, 50)
Y = 252 * 390
OUT_MD = journal.JOURNAL_DIR / "research" / "OVERSOLD_OPTIONS.md"
OUT_JSON = journal.JOURNAL_DIR / "research" / "oversold_options.json"


def signals(dates, closes):
    """[(entry index, exit index)] of the stock rule, one position at a time per symbol."""
    out, i = [], LONG_AVG
    while i < len(closes):
        if is_signal(closes[:i + 1]):
            j = i + 1
            while j < len(closes) and not (is_exit(closes[:j + 1]) or j - i >= MAX_DAYS):
                j += 1
            if j >= len(closes):
                break
            out.append((i, j))
            i = j + 1
            continue
        i += 1
    return out


def expiry_for(day):
    """The first Friday at least 14 days out (within 28)."""
    d = day + timedelta(days=14)
    while d.weekday() != 4:
        d += timedelta(days=1)
    return d


def minutes(api, symbols, day, start="13:00", end="21:00"):
    params = {"symbols": ",".join(symbols), "timeframe": "1Min", "start": f"{day}T{start}:00Z",
              "end": f"{day}T{end}:00Z", "limit": 10000}
    out = {}
    while True:
        page = api._request("GET", f"{DATA_URL}/v1beta1/options/bars", params) or {}
        for s, bars in (page.get("bars") or {}).items():
            out.setdefault(s, []).extend(bars)
        token = page.get("next_page_token")
        if not token:
            return {s: regular_session([parse_bar(b) for b in bars]) for s, bars in out.items()}
        params["page_token"] = token


def near(bars, t, before=10, after=5):
    """The bar closest to t within [t - before, t + after] minutes."""
    best = None
    for b in bars:
        m = (b["t"].hour * 60 + b["t"].minute) - (t.hour * 60 + t.minute)
        if -before <= m <= after and (best is None or abs(m) < abs(best[0])):
            best = (m, b)
    return best[1] if best else None


def stock_at(api, sym, day, t):
    bars = api.stock_bars(sym, datetime.combine(day, time(13, 0), timezone.utc),
                          datetime.combine(day, time(21, 0), timezone.utc), timeframe="1Min", feed="sip")
    b = near(regular_session([parse_bar(x) for x in bars]), t)
    return b["c"] if b else None


def trade(api, sym, day, exit_day):
    spot = stock_at(api, sym, day, ENTRY_AT)
    if not spot:
        return None, "no stock price at 15:50"
    exp = expiry_for(day)
    years = ((16 * 60) - (ENTRY_AT.hour * 60 + ENTRY_AT.minute) + (exp - day).days * 390 * 5 / 7) / Y
    step = 1.0 if spot < 300 else 5.0
    strikes = sorted({round(k * step, 2) for k in range(int(spot * 0.85 / step), int(spot * 1.01 / step) + 1)})
    names = {occ(sym, exp, k): k for k in strikes}
    opts = {}
    keys = list(names)
    for j in range(0, len(keys), 100):
        opts.update(minutes(api, keys[j:j + 100], day, "19:30", "21:00"))
    best = None
    for s, bars in opts.items():
        b = near(bars, ENTRY_AT)
        if not b or b["c"] <= 0:
            continue
        iv = implied_vol(b["c"], spot, names[s], years)
        if not iv:
            continue
        d = bs_delta(spot, names[s], years, iv, "call")
        if best is None or abs(d - TARGET) < abs(best[1] - TARGET):
            best = (s, d, b["c"], iv)
    if not best:
        return None, "no contract priced at 15:50"
    s, d, px, iv = best
    held = minutes(api, [s], exit_day).get(s) or []
    if not held:
        return None, f"{s}: no trade on the exit day"
    last = held[-1]["c"]
    row = {"symbol": sym, "entry": day.isoformat(), "exit": exit_day.isoformat(), "contract": s,
           "expiry": exp.isoformat(), "spot": spot, "delta": round(d, 3), "iv": round(iv, 3), "px": px, "out_px": last,
           "cost_one": round(px * 100, 0)}
    for slip in SLIPS:
        buy = max(px * (1 + slip), px + 0.01)
        sell = max(0.0, min(last * (1 - slip), last - 0.01))
        row[f"pnl_{int(slip * 100)}"] = round(sell / buy - 1, 4)
    return row, None


def cut(xs):
    xs = sorted(xs, reverse=True)
    a = lambda v: sum(v) / len(v) * 100 if v else float("nan")
    return {"n": len(xs), "avg": a(xs), "wo1": a(xs[1:]), "wo2": a(xs[2:]),
            "win": sum(x > 0 for x in xs) / len(xs) if xs else float("nan")}


def fmt(c):
    if not c["n"]:
        return "none"
    return f"{c['avg']:+.1f}% / {c['wo1']:+.1f}% / {c['wo2']:+.1f}% ({c['n']}, {c['win']:.0%} won)"


def main():
    api = Alpaca()
    end = last_day()
    bars = api.daily_bars_multi(SYMBOLS, datetime(2023, 1, 1, tzinfo=timezone.utc),
                                datetime.combine(end, time(23, 0), timezone.utc))
    series = {s: [(b["t"][:10], b["c"]) for b in bars.get(s, [])] for s in SYMBOLS}
    spy = dict(series["SPY"])
    spy_dates = [d for d, _ in series["SPY"]]
    rows, skipped, stock = [], [], []
    for sym in SYMBOLS:
        dates = [d for d, _ in series[sym]]
        closes = [c for _, c in series[sym]]
        for i, j in signals(dates, closes):
            if dates[i] < START.isoformat():
                continue
            k = spy_dates.index(dates[i])
            m1 = spy[dates[i]] / spy[spy_dates[k - 21]] - 1
            stock.append({"symbol": sym, "entry": dates[i], "pct": closes[j] / closes[i] - 1, "m1": m1})
            try:
                r, why = trade(api, sym, date.fromisoformat(dates[i]), date.fromisoformat(dates[j]))
            except AlpacaError as e:
                r, why = None, f"error {e}"
            if r:
                r["m1"] = round(m1, 4)
                r["stock_pct"] = round(closes[j] / closes[i] - 1, 4)
                rows.append(r)
            else:
                skipped.append({"symbol": sym, "entry": dates[i], "why": why})
            print(sym, dates[i], dates[j], (r or {}).get("contract"), (r or {}).get("pnl_10"), why or "", file=sys.stderr)
    last3 = (end - timedelta(days=92)).isoformat()
    res = {"through": end.isoformat(), "trades": rows, "skipped": skipped}
    lines = [f"# The oversold-ETF rule on real option prices (SUNDAY_TESTS 77)", "",
             f"Signals of the stock rule on {', '.join(SYMBOLS)} from {START} to {end}; the call nearest {TARGET} delta on "
             f"the first Friday 14-28 days out, bought at 15:50 on the signal day and sold at the last trade of the day the "
             f"stock trade ends. Result per trade: 10% costs each way / 5% (bracket); each cell is the average, without its "
             f"best trade and without its best two.", "",
             "| | stock (same signals) | call, 10% a side | call, 5% a side |", "|---|---|---|---|"]
    groups = (("last 3 months", lambda r: r["entry"] >= last3), ("all", lambda r: True),
              ("falling months", lambda r: r["m1"] < 0), ("rising months", lambda r: r["m1"] >= 0)) + tuple(
        (s, (lambda s: lambda r: r["symbol"] == s)(s)) for s in SYMBOLS)
    res["cells"] = {}
    for name, f in groups:
        cs = cut([x["pct"] for x in stock if f(x)])
        c10 = cut([r["pnl_10"] for r in rows if f(r)])
        c5 = cut([r["pnl_5"] for r in rows if f(r)])
        res["cells"][name] = {"stock": cs, "call10": c10, "call5": c5}
        lines.append(f"| {name} | {fmt(cs)} | {fmt(c10)} | {fmt(c5)} |")
    costs = sorted(r["cost_one"] for r in rows)
    med = costs[len(costs) // 2] if costs else 0
    res["median_contract_cost"] = med
    first = min((r["entry"] for r in rows), default=None)
    spy_held = (spy[spy_dates[-1]] / spy[first] - 1) if first else None
    lines += ["", f"One contract cost ${med:,.0f} at the median (cheapest ${costs[0]:,.0f}, dearest ${costs[-1]:,.0f})"
              if costs else "", "", f"Skipped {len(skipped)} signals (no price): "
              + ", ".join(f"{s['symbol']} {s['entry']}" for s in skipped), ""]
    if first:
        lines.append(f"SPY held from the first trade ({first}) to {spy_dates[-1]}: {spy_held * 100:+.1f}%.")
    OUT_JSON.write_text(json.dumps(res, indent=1, default=str) + "\n")
    OUT_MD.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
