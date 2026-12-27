"""SUNDAY_TESTS 95: the last half hour the other way, on data it was not seen on.

Item 93 (lasthalf.py) found no continuation on SPY and, read after the run, a small gain for the option on the other
side. That was the mirror of 22 cells looked at afterwards: an observation. Here the same two signals (the move from
the previous close to 15:30 and from the open to 15:30, 0.5% or more) on QQQ and IWM, each on its own move: at 15:30
buy the same-day option on the side against the move, nearest 0.35 and 0.50 delta, and sell it at 15:55; the trade
price, a cent a leg and 5% a side. And SPY's own 15:30-15:55 move after 0.5% from the previous close by year from
2016, to see when the sign changed.

    python -m zoh.research.lasthalf_fade            # fetch what is missing, then report
    python -m zoh.research.lasthalf_fade --report   # report from the stored rows

The bar (written 2026-12-13, SUNDAY_TESTS 95): a shadow challenger that fades the day's move at 15:30 only if on QQQ
and on IWM the other-side option at a cent a leg without its best two is above zero in rising months, in falling
months and over the last 3 months, with 60 or more trades on each. Read here, before the run (2026-12-27), as: the
same signal-and-delta pair has to pass on both funds. Months are split on SPY's one-month return the evening before,
as in 93.
"""
import argparse
import json
import math
import statistics as st
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ..alpaca import Alpaca, AlpacaError
from ..realopt import Y, daily_raw, implied_vol, occ
from ..strategy import ET, MARKET_OPEN, bs_delta
from .lasthalf import (COST_NAME, COSTS, M1530, M1555, START, TARGETS, at, cell, drop, full_session, minute_of,
                       option_window, ret, spy_minutes)

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "journal/research/lasthalf_fade.json"
OUT = ROOT / "journal/research/LASTHALF_FADE.md"
FUNDS = ("QQQ", "IWM")
SIGNALS = {"previous close to 15:30, 0.5%": "prev", "open to 15:30, 0.5%": "open"}
THRESHOLD = 0.005
EARLY = (date(2016, 1, 4), date(2024, 1, 31))


def option_legs(api, symbol, day, spot):
    """For each side and target delta: the contract nearest it at 15:30, its price then and at 15:55."""
    lo, hi = math.floor(spot * 0.988), math.ceil(spot * 1.012)
    grid = {occ(symbol, day, k, kind): (k, kind) for k in range(lo, hi + 1) for kind in ("call", "put")}
    bars = option_window(api, list(grid), day, M1530 - 1, 390)
    years = (390 - M1530) / Y
    out = {}
    for kind in ("call", "put"):
        cands = []
        for s, (k, kd) in grid.items():
            b = at(bars.get(s, []), M1530, 3) if kd == kind else None
            if not b or b[1] <= 0:
                continue
            iv = implied_vol(b[1], spot, k, years, kind)
            if iv:
                cands.append((abs(bs_delta(spot, k, years, iv, kind)), s, k, b))
        for target in TARGETS:
            if not cands:
                continue
            d, s, k, b = min(cands, key=lambda c: abs(c[0] - target))
            later = [x for x in bars[s] if x[0] > b[0]]
            ex = at(later, M1555, 3)
            stale = ex is None
            if stale:
                before = [x for x in later if x[0] < M1555]
                ex = before[-1] if before else None
            if ex is None:
                continue
            out[f"{kind}{int(target * 100)}"] = {"contract": s, "strike": k, "px": b[1], "delta": round(d, 3),
                                                 "out": ex[1], "stale": stale}
    return out


def collect_fund(api, symbol, saved, month):
    minutes = spy_minutes(api, symbol)
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    daily = daily_raw(api, symbol, START - timedelta(days=10), end)
    rows = {r["day"]: r for r in saved if r["opt"]}
    tried = 0
    for i, (day, _, close) in enumerate(daily):
        iso = day.isoformat()
        bars = minutes.get(iso)
        if day < START or iso in rows or not bars or i < 1 or iso not in month or not full_session(bars):
            continue
        b1530, b1555 = at(bars, M1530, 2), at(bars, M1555, 2)
        if not (b1530 and b1555):
            continue
        row = {"day": iso, "prev": daily[i - 1][2], "open": bars[0][1], "p1530": b1530[4], "p1555": b1555[4],
               "close": close, "m1": month[iso]}
        try:
            row["opt"] = option_legs(api, symbol, day, b1530[4])
        except AlpacaError as e:
            print(symbol, day, "options failed:", e, flush=True)
            continue
        tried += 1
        if not row["opt"]:                                   # no same-day contract or no prints in that half hour
            continue
        rows[iso] = row
        time.sleep(0.03)
        if tried % 100 == 0:
            print(symbol, day, len(rows), "rows of", tried, "days tried", flush=True)
    return sorted(rows.values(), key=lambda r: r["day"])


def spy_early(api):
    """SPY 2016-01 to 2024-01 from minute bars read in pieces and not kept: per day the previous close, the price at
    15:30 and at 15:55 (closes of those one-minute bars, as in 93)."""
    daily = daily_raw(api, "SPY", EARLY[0] - timedelta(days=10), EARLY[1] + timedelta(days=1))
    prev = {daily[i][0].isoformat(): daily[i - 1][2] for i in range(1, len(daily))}
    out, cur = [], EARLY[0]
    while cur <= EARLY[1]:
        nxt = min(cur + timedelta(days=21), EARLY[1] + timedelta(days=1))
        days = {}
        for raw in api.stock_bars("SPY", datetime.combine(cur, MARKET_OPEN, ET), datetime.combine(nxt, MARKET_OPEN, ET),
                                  feed="sip", adjustment="raw"):
            d, m = minute_of(raw["t"])
            if 0 <= m < 390:
                days.setdefault(d.isoformat(), []).append([m, raw["o"], raw["h"], raw["l"], raw["c"], raw["v"]])
        for iso, bars in sorted(days.items()):
            a, b = at(bars, M1530, 2), at(bars, M1555, 2)
            if a and b and iso in prev and full_session(bars):
                out.append({"day": iso, "prev": prev[iso], "open": bars[0][1], "p1530": a[4], "p1555": b[4]})
        print("spy early", cur, len(out), flush=True)
        cur = nxt
    return out


def collect(api, saved):
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    spy = daily_raw(api, "SPY", START - timedelta(days=60), end)
    closes = [c for _, _, c in spy]
    month = {spy[i][0].isoformat(): round(closes[i - 1] / closes[i - 22] - 1, 4) for i in range(22, len(spy))}
    out = dict(saved)
    for symbol in FUNDS:
        out[symbol] = collect_fund(api, symbol, saved.get(symbol, []), month)
        DATA.write_text(json.dumps(out, separators=(",", ":")))
    if not out.get("spy_early"):
        out["spy_early"] = spy_early(api)
        DATA.write_text(json.dumps(out, separators=(",", ":")))
    return out


# --- the rule ------------------------------------------------------------------------------------------------------

def move(r, ref):
    return r["p1530"] / r[ref] - 1


def fades(rows, ref, target):
    """[(row, leg on the side against the move, the fund's 15:30-15:55 move signed against the day's move)]."""
    out = []
    for r in rows:
        x = move(r, ref)
        if abs(x) < THRESHOLD:
            continue
        kind = "put" if x > 0 else "call"
        sign = -1 if x > 0 else 1
        out.append((r, r["opt"].get(f"{kind}{target}"), sign * (r["p1555"] / r["p1530"] - 1)))
    return out


def splits(last3):
    return {"all": lambda r: True, "last 3 months": lambda r: r["day"] >= last3,
            "rising months": lambda r: r["m1"] >= 0, "falling months": lambda r: r["m1"] < 0}


def passes(rows, ref, target, sp):
    """(ok, trades, {split: average without the best two}) at a cent a leg, for the bar."""
    ts = [t for t in fades(rows, ref, target) if t[1]]
    w2 = {k: drop([ret(t[1], "cent") for t in ts if f(t[0])], 2) for k, f in sp.items()}
    n = {k: sum(1 for t in ts if f(t[0])) for k, f in sp.items()}
    ok = len(ts) >= 60 and all(w2[k] > 0 for k in ("last 3 months", "rising months", "falling months"))
    return ok, len(ts), w2, n


def by_year(rows, ref="prev"):
    years = {}
    for r in rows:
        x = move(r, ref)
        if abs(x) >= THRESHOLD:
            years.setdefault(r["day"][:4], []).append((1 if x > 0 else -1) * (r["p1555"] / r["p1530"] - 1))
    return years


def report(data):
    L = ["# SUNDAY_TESTS 95: the last half hour the other way (QQQ and IWM same-day options, real minute prices)", "",
         "At 15:30 (the close of the 15:30 bar) the fund's own move names the day's side; the same-day option on the "
         "other side, nearest the target delta, is bought there and sold at the close of the 15:55 bar. Half days are "
         "left out. Months split on SPY's one-month return the evening before. Option cells: average / without the "
         "best one / without the best two, share above zero (trades). Stock cells: how often the fund went back "
         "against the day's move from 15:30 to 15:55, and the average of that move.", ""]
    verdict = {}
    for symbol in FUNDS:
        rows = data.get(symbol, [])
        if not rows:
            L += [f"## {symbol}", "", "No rows.", ""]
            continue
        last3 = (date.fromisoformat(rows[-1]["day"]) - timedelta(days=91)).isoformat()
        sp = splits(last3)
        L += [f"## {symbol}: {len(rows)} full sessions with same-day option prints, {rows[0]['day']} to "
              f"{rows[-1]['day']}", "", "| signal | " + " | ".join(sp) + " |", "|---|" + "---|" * len(sp)]
        for name, ref in SIGNALS.items():
            ts = fades(rows, ref, 35)
            cells = []
            for f in sp.values():
                xs = [t[2] for t in ts if f(t[0])]
                cells.append(f"{sum(x > 0 for x in xs) / len(xs):.0%} back, {st.mean(xs) * 1e4:+.1f} bp ({len(xs)})"
                             if xs else "n/a (0)")
            L.append(f"| the fund, {name} | " + " | ".join(cells) + " |")
        L.append("")
        for target in (35, 50):
            for cost in COSTS:
                L += [f"**The option against the move, nearest {target / 100:.2f} delta, {COST_NAME[cost]}**", "",
                      "| signal | " + " | ".join(sp) + " |", "|---|" + "---|" * len(sp)]
                for name, ref in SIGNALS.items():
                    ts = [t for t in fades(rows, ref, target) if t[1]]
                    L.append(f"| {name} | " + " | ".join(
                        cell([ret(t[1], cost) for t in ts if f(t[0])]) for f in sp.values()) + " |")
                L.append("")
        legs = [r["opt"][k] for r in rows for k in ("call35", "put35") if k in r["opt"]]
        med = st.median(l["px"] for l in legs)
        L += [f"The 0.35-delta contract cost a median ${med:.2f} at 15:30 (a cent a leg is {0.02 / med:.1%} of it a "
              f"round trip); {sum(l['stale'] for l in legs)} of {len(legs)} legs had no print in 15:55-15:58 and were "
              "sold at their last print before it.", ""]
        for name, ref in SIGNALS.items():
            for target in (35, 50):
                verdict.setdefault((name, target), {})[symbol] = passes(rows, ref, target, sp)

    L += ["## The bar (written 2026-12-13; the reading of it written 2026-12-27 before the run)", "",
          "A shadow challenger only if the same signal-and-delta pair, at a cent a leg without its best two, is above "
          "zero in rising months, in falling months and over the last 3 months with 60 or more trades, on QQQ and on "
          "IWM.", ""]
    passed = []
    for (name, target), funds in verdict.items():
        parts = []
        for symbol in FUNDS:
            if symbol not in funds:
                parts.append(f"{symbol} no rows")
                continue
            ok, n, w2, _ = funds[symbol]
            parts.append(f"{symbol} {n} trades, last 3 months {w2['last 3 months']:+.0%}, rising "
                         f"{w2['rising months']:+.0%}, falling {w2['falling months']:+.0%} "
                         f"({'passes' if ok else 'fails'})")
        both = all(symbol in funds and funds[symbol][0] for symbol in FUNDS)
        if both:
            passed.append(f"{name} at {target / 100:.2f} delta")
        L.append(f"- {name}, {target / 100:.2f} delta: " + "; ".join(parts) + f". {'PASSES' if both else 'Fails'}.")
    L += ["", f"{len(passed)} of {len(verdict)} pairs pass on both funds"
              + (": " + "; ".join(passed) + "." if passed else "."), ""]

    early = data.get("spy_early", [])
    if early:
        L += [f"## SPY before the option sample: {early[0]['day']} to {early[-1]['day']} ({len(early)} full sessions)",
              "", "After 0.5% from the previous close at 15:30, SPY's 15:30-15:55 move signed the day's way "
              "(above 50% and a positive average is continuation, below is a move back).", "",
              "| year | days | went on | average |", "|---|---|---|---|"]
        for y, xs in sorted(by_year(early).items()):
            L.append(f"| {y} | {len(xs)} | {sum(x > 0 for x in xs) / len(xs):.0%} | {st.mean(xs) * 1e4:+.1f} bp |")
        allx = [x for xs in by_year(early).values() for x in xs]
        L += [f"| 2016 to 2024-01 | {len(allx)} | {sum(x > 0 for x in allx) / len(allx):.0%} | "
              f"{st.mean(allx) * 1e4:+.1f} bp |", "",
              "From the open to 15:30 instead: " + "; ".join(
                  f"{y} {sum(x > 0 for x in xs) / len(xs):.0%}, {st.mean(xs) * 1e4:+.1f} bp ({len(xs)})"
                  for y, xs in sorted(by_year(early, 'open').items())) + ".", ""]
    OUT.write_text("\n".join(L))
    print("\n".join(L))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--report", action="store_true")
    a = p.parse_args()
    saved = json.loads(DATA.read_text()) if DATA.exists() else {}
    if not a.report:
        saved = collect(Alpaca(), saved)
        DATA.write_text(json.dumps(saved, separators=(",", ":")))
    report(saved)


if __name__ == "__main__":
    main()
