"""SUNDAY_TESTS 91, the wider sample: T7's gap line on the upgrades of the other large caps.

gapline.py had 60 strict upgrades on our own names and no group of 30. The stored wide events
(slowdrift_wide_events.json: strict pre-market upgrades on about 100 large caps outside our 25, 2024-02 on) were
priced in WEEK47 at 0.30 and 0.45 delta only and their rows were not kept. Here each is priced the way catalyst_open
trades it: the call nearest 0.10 delta on the nearest expiry, bought at 09:31 if the stock is not below its open,
10% a side, the trail armed at 1.5x, sold on day one. Rows are kept (gapline_wide.json) and the run resumes.

    python -m zoh.research.gapline_wide            # price what is missing, then report
    python -m zoh.research.gapline_wide --report   # report from the stored rows
"""
import argparse
import json
import statistics as st
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ..alpaca import Alpaca, AlpacaError
from ..realopt import at_or_after, daily_raw
from ..strategy import hhmm
from . import exits
from .gapline import RULE, cell
from .lasthalf import drop

R = Path(__file__).resolve().parents[2] / "journal/research"
EVENTS, DATA, OUT = R / "slowdrift_wide_events.json", R / "gapline_wide.json", R / "GAPLINE_WIDE.md"
GROUPS = {"under 1.5%": lambda r: r["gap"] < 0.015, "1.5% to 3%": lambda r: 0.015 <= r["gap"] < 0.03,
          "over 3%": lambda r: r["gap"] >= 0.03, "past the 1.5% line": lambda r: r["gap"] >= 0.015,
          "inside the 3% line": lambda r: r["gap"] < 0.03}


def upgrades():
    return [e for e in json.loads(EVENTS.read_text())["events"]
            if e["kind"] == "call" and exits.STRICT.search(e["headline"])]


def one(api, ev, daily, spy):
    """One priced row, {"skip": why} when the event cannot be priced, None on a data error (retried next run)."""
    sym, day = ev["sym"], date.fromisoformat(ev["day"])
    bars = daily.get(sym)
    i = next((k for k, (d, _, _) in enumerate(bars or []) if d == day), None)
    j = next((k for k, (d, _, _) in enumerate(spy) if d == day), None)
    if not i or not j or j < 22:
        return {"skip": "no daily bar"}
    _, o, c = bars[i]
    prev = bars[i - 1][2]
    expiry = exits.nearest_expiry(sym, day)
    if not expiry:
        return {"skip": "no expiry"}
    minute, _ = exits.spot_at(api, sym, day, hhmm("09:32"))
    b = at_or_after(minute, hhmm("09:31"), 3) if minute else None
    if not b:
        return None
    if b["c"] < minute[0]["o"]:
        return {"skip": "below its open at 09:31"}
    r = exits.price(api, sym, day, expiry, hhmm("09:32"), b["c"], "call", "upgrade", None, headline=ev["headline"][:90])
    p = (r or {}).get("picks", {}).get("d0.10")
    if not p:
        return {"skip": "no contract priced"}
    return {"gap": round(o / prev - 1, 5), "oc": round(c / o - 1, 5), "m1": round(spy[j - 1][2] / spy[j - 22][2] - 1, 4),
            "expiry": expiry.isoformat(), "strike": p["strike"], "delta": p["delta"], "px": p["px"],
            "ret": p["exits_10"][RULE], "hold": p["exits_10"]["hold"], "ret5": p["exits_5"][RULE]}


def collect(api, log=print):
    rows = json.loads(DATA.read_text()) if DATA.exists() else {}
    todo = [e for e in upgrades() if f"{e['sym']} {e['day']}" not in rows]
    if not todo:
        return rows
    exits.DELTAS["upgrade"], exits.SWINGS = (0.10,), ()          # one pick an event: the contract catalyst_open buys
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    start = date(2023, 12, 1)
    spy = daily_raw(api, "SPY", start, end)
    daily = {}
    for n, ev in enumerate(todo, 1):
        sym = ev["sym"]
        try:
            if sym not in daily:
                daily[sym] = daily_raw(api, sym, start, end)
            row = one(api, ev, daily, spy)
        except AlpacaError as e:
            log(f"{sym} {ev['day']}: {e}")
            row = None
        if row is not None:
            rows[f"{sym} {ev['day']}"] = {"sym": sym, "day": ev["day"], "headline": ev["headline"][:90], **row}
        if n % 20 == 0 or n == len(todo):
            DATA.write_text(json.dumps(rows))
            log(f"{n} of {len(todo)} done, {sum('ret' in r for r in rows.values())} priced")
    return rows


def report(rows):
    every = list(rows.values())
    priced = [r for r in every if "ret" in r]
    skips = {}
    for r in every:
        if "skip" in r:
            skips[r["skip"]] = skips.get(r["skip"], 0) + 1
    last3 = (date.fromisoformat(max(r["day"] for r in priced)) - timedelta(days=91)).isoformat()
    sp = {"all": lambda r: True, "last 3 months": lambda r: r["day"] >= last3,
          "rising months": lambda r: r["m1"] >= 0, "falling months": lambda r: r["m1"] < 0}
    L = ["# SUNDAY_TESTS 91, the wider sample: T7's gap line on the other large caps' upgrades", "",
         f"{len(priced)} of {len(upgrades())} strict pre-market upgrades on {len({r['sym'] for r in priced})} large caps "
         f"outside our 25, {min(r['day'] for r in priced)} to {max(r['day'] for r in priced)}: the call nearest 0.10 "
         "delta on the nearest expiry bought at 09:31, 10% a side, catalyst_open's live exit (trail armed at 1.5x, 40% "
         "giveback) sold on day one. Cells: average / without the best one / without the best two, share above zero "
         "(events). Months split on SPY's one-month return the evening before. Left out: "
         + ("; ".join(f"{k} {v}" for k, v in sorted(skips.items())) or "none") + ". "
         f"Median contract ${st.median(r['px'] for r in priced):.2f}, median delta "
         f"{st.median(r['delta'] for r in priced):.2f}; {sum(r['expiry'] == r['day'] for r in priced)} expired the same day.",
         "", "## By the gap at the open", "",
         "| group | stock, open to close | " + " | ".join(sp) + " | held to the day's end, all | at 5% a side, all |",
         "|---|---|" + "---|" * (len(sp) + 2)]
    for name, f in GROUPS.items():
        rs = [r for r in priced if f(r)]
        stock = f"{st.mean(r['oc'] for r in rs):+.2%}, {sum(r['oc'] > 0 for r in rs) / len(rs):.0%} up" if rs else "n/a"
        L.append(f"| {name} | {stock} | " + " | ".join(cell([r["ret"] for r in rs if g(r)]) for g in sp.values())
                 + f" | {cell([r['hold'] for r in rs])} | {cell([r['ret5'] for r in rs])} |")
    inside = [r for r in priced if r["gap"] < 0.015]
    past = [r for r in priced if r["gap"] >= 0.015]
    w2 = lambda rs, f: drop([r["ret"] for r in rs if f(r)], 2)
    side = ("rising months", "falling months")
    counts = {k: (sum(1 for r in inside if sp[k](r)), sum(1 for r in past if sp[k](r))) for k in side}
    enough = all(min(c) >= 30 for c in counts.values())
    gaps = {k: w2(inside, sp[k]) - w2(past, sp[k]) for k in side if min(counts[k]) >= 3}
    worse = enough and all(gaps.get(k, 0) >= 0.10 for k in side)
    L += ["", "## The bar (written 2026-12-08 before the run)", "",
          "catalyst_open skips an entry past T7's line only if the past-the-line group is worse than the inside group "
          "by 10 points or more without its best two in rising and in falling months, with 30 or more events in each "
          "group.", "",
          f"Inside the 1.5% line {len(inside)} events, past it {len(past)}; rising months {counts[side[0]][0]} against "
          f"{counts[side[0]][1]}, falling {counts[side[1]][0]} against {counts[side[1]][1]}. Inside minus past, without "
          "the best two: " + ", ".join(f"{k} {v * 100:+.0f} points" for k, v in gaps.items()) + ". "
          + ("The counts reach 30 in each cell. " if enough else "The counts do not reach 30 in each cell. ")
          + ("The bar is met." if worse else "The bar is not met: T7 stays as written."), ""]
    OUT.write_text("\n".join(L))
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true", help="report from the stored rows only")
    args = ap.parse_args()
    rows = json.loads(DATA.read_text()) if args.report else collect(Alpaca())
    print(report(rows))


if __name__ == "__main__":
    main()
