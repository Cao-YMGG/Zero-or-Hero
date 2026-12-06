"""SUNDAY_TESTS 88: the open-drive entry minute on SPY, 09:35 and 09:45 against 10:00, on real option prices.

The live spy_open_drive buys at 10:00 when SPY is 0.5% or more from its open (call above, put below; the put ledger
trails). The other Claude runs the same contracts from 09:35 and from 10:00 (24 and 32 days). Here every SPY session
since 2024-02 is priced three ways from one request per side: at 09:35 with SPY 0.25% from its open, at 09:45 with
0.35%, at 10:00 with 0.5% (the live rule). Each signal buys the same-day contract nearest 0.35 delta at that minute and
exits as the live ledger does (call: all out at 3x, else 15:30; put: trail, armed at 2x, out at 60% of the peak), with
holding to 15:30 shown beside. Costs: 10% of the price a side, and a cent a leg (SPY same-day spreads are about a cent).

The bar, written 2026-12-01 before the run: an earlier entry replaces 10:00 only if it beats 10:00 without its best
three in rising and in falling months (SPY's one-month return at the evening before) at both costs, on 100 or more
trades; one side only makes it a shadow challenger with that side as its condition; otherwise an observation.

    python -m zoh.research.entryminute            # scan and price (cached in entryminute.json), write ENTRYMINUTE.md
    python -m zoh.research.entryminute --report   # rebuild the report from the cache
"""
import argparse
import json
import statistics as st
import time
from datetime import date, datetime, timedelta, timezone

from .. import journal
from ..alpaca import Alpaca, AlpacaError
from ..realopt import Y, at_or_after, daily_raw, implied_vol, occ, option_minutes, strike_grid
from ..strategy import ET, MARKET_OPEN, bs_delta, hhmm, parse_bar, regular_session
from .opendrive import exits

DIR = journal.ROOT / "journal" / "research"
DATA, OUT = DIR / "entryminute.json", DIR / "ENTRYMINUTE.md"
START = date(2024, 2, 1)
TIMES = {"09:35": 0.0025, "09:45": 0.0035, "10:00": 0.005}
TARGET = 0.35
LIVE = {"call": "take3", "put": "trail"}
COSTS = {"10pct": 0.10, "cent": 0.0}


def leg(bars, entry_bar, slip):
    px = entry_bar["c"]
    entry = max(px * (1 + slip), px + 0.01)
    path = [(x["t"], x["c"]) for x in bars if x["t"] > entry_bar["t"]]
    return exits(path, entry, slip)


def price_day(api, day, stock, kind, wanted):
    """For one day and side: {time: {cost: exits}} for each entry time in `wanted`."""
    spot0 = stock[0]["o"]
    grid = {occ("SPY", day, k, kind): k for k in strike_grid(spot0, kind, 0.03)}
    keys, opts = list(grid), {}
    for j in range(0, len(keys), 100):
        opts.update(option_minutes(api, keys[j:j + 100], day))
    out = {}
    for t in wanted:
        tt = hhmm(t)
        sbar = at_or_after(stock, tt, 2)
        if not sbar:
            continue
        spot = sbar["c"]
        years = (16 * 60 - (tt.hour * 60 + tt.minute)) / Y
        best = None
        for s, bars in opts.items():
            b = at_or_after(bars, tt, 3)
            if not b or b["c"] <= 0:
                continue
            iv = implied_vol(b["c"], spot, grid[s], years, kind)
            if not iv:
                continue
            d = abs(bs_delta(spot, grid[s], years, iv, kind))
            if best is None or abs(d - TARGET) < abs(best[0] - TARGET):
                best = (d, s, b)
        if not best:
            continue
        d, s, b = best
        out[t] = {"contract": s, "px": b["c"], "delta": round(d, 3),
                  **{c: leg(opts[s], b, slip) for c, slip in COSTS.items()}}
    return out


def collect(api, saved):
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    through = date.fromisoformat(saved["through"]) if saved.get("through") else START - timedelta(days=1)
    rows = list(saved.get("rows", []))
    days = daily_raw(api, "SPY", START - timedelta(days=45), end)
    closes = {d: c for d, _, c in days}
    order = [d for d, _, _ in days]
    last = through
    for i, (day, o, _) in enumerate(days):
        if day < START or day <= through:
            continue
        last = day
        start = datetime.combine(day, MARKET_OPEN, ET)
        try:
            stock = regular_session([parse_bar(b) for b in api.stock_bars(
                "SPY", start, start + timedelta(minutes=32), feed="sip", adjustment="raw")])
        except AlpacaError:
            continue
        if not stock:
            continue
        sig = {}
        for t, need in TIMES.items():
            b = at_or_after(stock, hhmm(t), 2)
            if not b:
                continue
            move = b["c"] / stock[0]["o"] - 1
            if abs(move) >= need:
                sig[t] = ("call" if move > 0 else "put", round(move, 4))
        if not sig:
            continue
        prev = order[i - 1]
        month_ago = order[max(0, i - 22)]
        m1 = closes[prev] / closes[month_ago] - 1
        for kind in ("call", "put"):
            wanted = [t for t, (k, _) in sig.items() if k == kind]
            if not wanted:
                continue
            try:
                priced = price_day(api, day, stock, kind, wanted)
            except AlpacaError:
                priced = {}
            time.sleep(0.05)
            for t, p in priced.items():
                rows.append({"day": day.isoformat(), "time": t, "kind": kind, "move": sig[t][1],
                             "m1": round(m1, 4), **p})
        if len(rows) % 50 == 0:
            print(day, len(rows), flush=True)
    rows.sort(key=lambda r: (r["day"], r["time"]))
    return {"through": last.isoformat(), "rows": rows}


def stats(xs):
    if not xs:
        return "n/a (0)"
    s = sorted(xs, reverse=True)
    avg = st.mean(xs)
    w1 = st.mean(s[1:]) if len(s) > 1 else float("nan")
    w3 = st.mean(s[3:]) if len(s) > 3 else float("nan")
    win = sum(x > 0 for x in xs) / len(xs)
    return f"{avg:+.0%} / {w1:+.0%} / {w3:+.0%}, {win:.0%} win ({len(xs)})"


def value(r, cost, rule=None):
    return r[cost][rule or LIVE[r["kind"]]]


def report(data):
    rows = data["rows"]
    end = max(r["day"] for r in rows)
    last3 = (date.fromisoformat(end) - timedelta(days=91)).isoformat()
    lines = ["# SUNDAY_TESTS 88: the open-drive entry minute on SPY (real option prices)", "",
             f"Every SPY session 2024-02-01 to {end}; contract nearest 0.35 delta at the entry minute; live exits "
             "(call all out at 3x, put trail; both else 15:30). Cells: average / without the best one / without the best "
             "three, win rate (trades). Months split on SPY's one-month return at the evening before.", ""]
    for cost in COSTS:
        lines += [f"## Cost: {'10% of the price a side' if cost == '10pct' else 'a cent a leg'}", "",
                  "| entry (move needed) | all | last 3 months | rising months | falling months | hold to 15:30, all |",
                  "|---|---|---|---|---|---|"]
        for t, need in TIMES.items():
            xs = [r for r in rows if r["time"] == t]
            lines.append(f"| {t} ({need:.2%}) | {stats([value(r, cost) for r in xs])} | "
                         f"{stats([value(r, cost) for r in xs if r['day'] >= last3])} | "
                         f"{stats([value(r, cost) for r in xs if r['m1'] >= 0])} | "
                         f"{stats([value(r, cost) for r in xs if r['m1'] < 0])} | "
                         f"{stats([value(r, cost, 'hold') for r in xs])} |")
        lines.append("")
        lines += ["| entry, by side | calls | puts |", "|---|---|---|"]
        for t in TIMES:
            xs = [r for r in rows if r["time"] == t]
            lines.append(f"| {t} | {stats([value(r, cost) for r in xs if r['kind'] == 'call'])} | "
                         f"{stats([value(r, cost) for r in xs if r['kind'] == 'put'])} |")
        lines.append("")
    lines += ["## As an account (one contract nearest 0.35 delta for up to half the ledger, $500 start, as the live "
              "ledger buys)", "", "| entry | cost | trades taken (skipped: over half the ledger) | end | worst fall |",
              "|---|---|---|---|---|"]
    for t in TIMES:
        for cost, slip in COSTS.items():
            eq, peak, worst, taken, skipped = 500.0, 500.0, 0.0, 0, 0
            for r in [x for x in rows if x["time"] == t]:
                spend = max(r["px"] * (1 + slip), r["px"] + 0.01) * 100
                if spend > eq / 2:
                    skipped += 1
                    continue
                taken += 1
                eq += spend * value(r, cost)
                peak = max(peak, eq)
                worst = min(worst, eq / peak - 1)
            lines.append(f"| {t} | {cost} | {taken} ({skipped}) | ${eq:,.0f} | {worst:.0%} |")
    lines.append("")
    # the bar
    def w3(xs):
        s = sorted(xs, reverse=True)
        return st.mean(s[3:]) if len(s) > 3 else float("nan")
    verdict = []
    for t in ("09:35", "09:45"):
        ok = {}
        for cost in COSTS:
            for side, test in (("rising", lambda r: r["m1"] >= 0), ("falling", lambda r: r["m1"] < 0)):
                early = [value(r, cost) for r in rows if r["time"] == t and test(r)]
                late = [value(r, cost) for r in rows if r["time"] == "10:00" and test(r)]
                ok[(cost, side)] = (w3(early) > w3(late), len(early))
        n = len([r for r in rows if r["time"] == t])
        rising = all(ok[(c, "rising")][0] for c in COSTS)
        falling = all(ok[(c, "falling")][0] for c in COSTS)
        if n >= 100 and rising and falling:
            v = "passes: replaces 10:00"
        elif n >= 100 and (rising or falling):
            v = f"one side only ({'rising' if rising else 'falling'} months): a shadow challenger at most"
        else:
            v = "fails: an observation"
        verdict.append(f"- {t}: {n} trades; beats 10:00 without the best three in rising months at both costs: "
                       f"{rising}; in falling months: {falling}. Verdict: {v}.")
    lines += ["## The bar (written 2026-12-01 before the run)", ""] + verdict + [""]
    OUT.write_text("\n".join(lines))
    print("\n".join(lines))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    saved = json.loads(DATA.read_text()) if DATA.exists() else {}
    if not a.report:
        saved = collect(Alpaca(), saved)
        DATA.write_text(json.dumps(saved))
    report(saved)


if __name__ == "__main__":
    main()
