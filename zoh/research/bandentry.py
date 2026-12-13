"""SUNDAY_TESTS 94: a threshold scaled to the usual move, and a stop, against the fixed 0.5% (real option prices).

Zarattini, Aziz, Barbon (2024) enter SPY when price is beyond max(open, prior close) x (1 + m) or under
min(open, prior close) x (1 - m), m the 14-day average absolute move from the open to that clock time, checked each
half hour from 10:00, and leave when price comes back through the band or VWAP. Here the same entries and exits are
priced on the same-day SPY option nearest 0.35 delta, beside spy_open_drive's own entry (0.5% from the open at 10:00)
and its live exits.

    python -m zoh.research.bandentry            # fetch what is missing, then report
    python -m zoh.research.bandentry --report
"""
import argparse
import gzip
import json
import math
import statistics as st
import time
from datetime import date, datetime, timedelta, timezone

from ..alpaca import Alpaca, AlpacaError
from ..realopt import Y, daily_raw, implied_vol, occ
from ..strategy import bs_delta
from .lasthalf import CACHE, ROOT, START, at, drop, full_session, option_window, spy_minutes

DATA = ROOT / "journal/research/bandentry.json"
OUT = ROOT / "journal/research/BANDENTRY.md"
PATHS = CACHE / "bandentry_paths.json.gz"
TARGET = 0.35
OURS = 0.005
LOOKBACK = 14
MARKS = list(range(30, 361, 30))            # 10:00 ... 15:30, minutes after 09:30
ENTRY_MARKS = [m for m in MARKS if m <= 270]  # entries to 14:00
TIME_EXIT = 375                             # 15:45, the live exit time
COSTS = ("trade", "cent", "5pct")
COST_NAME = {"trade": "the trade price", "cent": "a cent a leg", "5pct": "5% of the price a side"}
EXITS = {"hold": "hold to 15:45", "live": "live (call: all out at 3x; put: trail from 3x, 40% giveback)",
         "vwap": "out when back through VWAP (half-hour checks)",
         "band": "out when back through the band or VWAP (the paper's stop)",
         "live_vwap": "live, plus the VWAP stop"}


# --- the stock side ------------------------------------------------------------------------------------------------

def day_marks(bars):
    """{mark: (price, vwap)} at each half-hour mark: the close of the bar that starts there (or the next one within
    two minutes when that minute had no print), VWAP through it."""
    out, pv, vol, wanted = {}, 0.0, 0.0, sorted(set(MARKS) | {TIME_EXIT})
    for m, _, h, l, c, v in bars:
        pv += (h + l + c) / 3 * v
        vol += v
        while wanted and m > wanted[0] + 2:
            wanted.pop(0)
        if wanted and m >= wanted[0]:
            out[wanted.pop(0)] = (c, pv / vol if vol else c)
    return out


def bands(days, order, i):
    """{mark: m} for session i: the average absolute move from the open to that mark over the 14 sessions before."""
    past = [days[d] for d in order[max(0, i - LOOKBACK):i]]
    out = {}
    for mark in MARKS:
        xs = [abs(p["marks"][mark][0] / p["open"] - 1) for p in past if mark in p["marks"]]
        if len(xs) == LOOKBACK:
            out[mark] = st.mean(xs)
    return out


def entries(day, band):
    """[(tag, mark, kind)] for one session: ours at 10:00, the band at 10:00, the band's first later breakout."""
    out = []
    o, prev, marks = day["open"], day["prev"], day["marks"]
    if 30 in marks:
        move = marks[30][0] / o - 1
        if abs(move) >= OURS:
            out.append(("ours", 30, "call" if move > 0 else "put"))
    hi, lo = max(o, prev), min(o, prev)
    for mark in ENTRY_MARKS:
        if mark not in marks or mark not in band:
            continue
        p = marks[mark][0]
        kind = "call" if p > hi * (1 + band[mark]) else "put" if p < lo * (1 - band[mark]) else None
        if kind:
            out.append(("band10" if mark == 30 else "later", mark, kind))
            break
    return out


def stops(day, band, mark, kind):
    """The first half-hour mark after the entry at which each stop is hit: {'vwap': mark or None, 'band': ...}."""
    hi, lo = max(day["open"], day["prev"]), min(day["open"], day["prev"])
    out = {"vwap": None, "band": None}
    for m in MARKS:
        if m <= mark or m not in day["marks"]:
            continue
        p, vwap = day["marks"][m]
        back_vwap = p < vwap if kind == "call" else p > vwap
        if m in band:
            edge = max(hi * (1 + band[m]), vwap) if kind == "call" else min(lo * (1 - band[m]), vwap)
            back_band = p < edge if kind == "call" else p > edge
        else:
            back_band = back_vwap
        if back_vwap and out["vwap"] is None:
            out["vwap"] = m
        if back_band and out["band"] is None:
            out["band"] = m
    return out


# --- the option side -----------------------------------------------------------------------------------------------

def pick(api, day, spot, mark, kind):
    """The contract nearest 0.35 delta at the entry mark and its minute path from there: (symbol, strike, delta, path)."""
    lo, hi = math.floor(spot * 0.97), math.ceil(spot * 1.03)
    ks = range(math.floor(spot), hi + 1) if kind == "call" else range(lo, math.ceil(spot) + 1)
    grid = {occ("SPY", day, k, kind): k for k in ks}
    first = option_window(api, list(grid), day, mark, mark + 4)
    years = (390 - mark) / Y
    best = None
    for s, bars in first.items():
        b = at(bars, mark, 3)
        if not b or b[1] <= 0:
            continue
        iv = implied_vol(b[1], spot, grid[s], years, kind)
        if not iv:
            continue
        d = abs(bs_delta(spot, grid[s], years, iv, kind))
        if best is None or abs(d - TARGET) < abs(best[0] - TARGET):
            best = (d, s, b)
    if not best:
        return None
    d, s, b = best
    path = option_window(api, [s], day, b[0], 390).get(s, [])
    return s, grid[s], round(d, 3), [list(x) for x in path]


def price_at(path, minute):
    """The option's print at `minute` (up to 3 minutes later), else its last print before it."""
    b = at(path, minute, 3)
    if b:
        return b[1]
    before = [x for x in path if x[0] < minute]
    return before[-1][1] if before else None


def results(path, kind, stop):
    """{cost: {exit rule: fraction made}} for one trade. path[0] is the entry print."""
    px = path[0][1]
    after = [x for x in path[1:] if x[0] <= TIME_EXIT]
    out = {}
    for cost in COSTS:
        entry = px if cost == "trade" else px + 0.01 if cost == "cent" else max(px * 1.05, px + 0.01)
        bid = (lambda c: c) if cost == "trade" else (lambda c: max(c - 0.01, 0.0)) if cost == "cent" else \
            (lambda c: max(min(c * 0.95, c - 0.01), 0.0))
        sell = lambda minute: bid(price_at(path, minute) or px)
        end = sell(TIME_EXIT)

        def live(until):
            """Live rule up to a minute: (sale, minute) or None."""
            peak = 0.0
            for m, c in after:
                if m >= until:
                    return None
                b = bid(c)
                peak = max(peak, b)
                if kind == "call" and b >= 3 * entry:
                    return b
                if kind == "put" and peak >= 3 * entry and b <= max(entry, 0.6 * peak):
                    return b
            return None

        r = {"hold": end, "live": live(TIME_EXIT)}
        r["live"] = end if r["live"] is None else r["live"]
        for name in ("vwap", "band"):
            r[name] = sell(stop[name]) if stop[name] else end
        early = live(stop["vwap"] or TIME_EXIT)
        r["live_vwap"] = early if early is not None else r["vwap"]
        out[cost] = {k: round(v / entry - 1, 4) for k, v in r.items()}
    return out


def collect(api, saved):
    minutes = spy_minutes(api)
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    spy = daily_raw(api, "SPY", START - timedelta(days=60), end)
    closes = {d.isoformat(): c for d, _, c in spy}
    dates = [d.isoformat() for d, _, _ in spy]
    days, order = {}, []
    for j, iso in enumerate(dates):
        bars = minutes.get(iso)
        if not bars or j < 22 or not full_session(bars) or TIME_EXIT not in day_marks(bars):
            continue
        days[iso] = {"open": bars[0][1], "prev": closes[dates[j - 1]], "marks": day_marks(bars),
                     "m1": round(closes[dates[j - 1]] / closes[dates[j - 22]] - 1, 4)}
        order.append(iso)
    paths = json.loads(gzip.decompress(PATHS.read_bytes())) if PATHS.exists() else {}
    rows = []
    for i, iso in enumerate(order):
        band = bands(days, order, i)
        if not band:
            continue
        day = days[iso]
        for tag, mark, kind in entries(day, band):
            key = f"{iso}|{mark}|{kind}"
            if key not in paths:
                try:
                    paths[key] = pick(api, date.fromisoformat(iso), day["marks"][mark][0], mark, kind)
                except AlpacaError as e:
                    print(iso, "options failed:", e, flush=True)
                    continue
                time.sleep(0.03)
                if len(paths) % 50 == 0:
                    print(iso, len(paths), flush=True)
                    PATHS.write_bytes(gzip.compress(json.dumps(paths).encode()))
            got = paths[key]
            if not got or len(got[3]) < 2:
                continue
            s, strike, delta, path = got
            stop = stops(day, band, mark, kind)
            sign = 1 if kind == "call" else -1
            rows.append({"day": iso, "tag": tag, "mark": mark, "kind": kind, "m1": day["m1"], "contract": s,
                         "px": path[0][1], "delta": delta, "band": round(band[mark], 5),
                         "stock": round(sign * (day["marks"][TIME_EXIT][0] / day["marks"][mark][0] - 1), 5),
                         "stop": stop, **results(path, kind, stop)})
    PATHS.write_bytes(gzip.compress(json.dumps(paths).encode()))
    return {"through": order[-1], "sessions": len([d for i, d in enumerate(order) if i >= LOOKBACK]), "rows": rows}


# --- report --------------------------------------------------------------------------------------------------------

def cell(xs):
    if not xs:
        return "n/a (0)"
    return f"{st.mean(xs):+.0%} / {drop(xs, 1):+.0%} / {drop(xs, 2):+.0%}, {sum(x > 0 for x in xs) / len(xs):.0%} ({len(xs)})"


def account(rows, cost, rule):
    eq, peak, worst, taken, skipped = 500.0, 500.0, 0.0, 0, 0
    for r in rows:
        px = r["px"]
        spend = (px if cost == "trade" else px + 0.01 if cost == "cent" else max(px * 1.05, px + 0.01)) * 100
        if spend > eq / 2:
            skipped += 1
            continue
        taken += 1
        eq += spend * r[cost][rule]
        peak = max(peak, eq)
        worst = min(worst, eq / peak - 1)
    return taken, skipped, eq, worst


def report(data):
    rows = data["rows"]
    end = data["through"]
    last3 = (date.fromisoformat(end) - timedelta(days=91)).isoformat()
    sp = {"all": lambda r: True, "last 3 months": lambda r: r["day"] >= last3,
          "rising months": lambda r: r["m1"] >= 0, "falling months": lambda r: r["m1"] < 0}
    ours = {(r["day"], r["kind"]): r for r in rows if r["tag"] == "ours"}
    band = {(r["day"], r["kind"]): r for r in rows if r["tag"] == "band10"}
    later = [r for r in rows if r["tag"] == "later"]
    groups = {"ours: 0.5% from the open at 10:00": list(ours.values()),
              "the band at 10:00": list(band.values()),
              "both (same day, same side)": [r for k, r in ours.items() if k in band],
              "ours only": [r for k, r in ours.items() if k not in band],
              "the band only": [r for k, r in band.items() if k not in ours],
              "the band's first later breakout (10:30 to 14:00)": later}
    L = ["# SUNDAY_TESTS 94: the band entry and the VWAP stop against the fixed 0.5% (real option prices)", "",
         f"{data['sessions']} full SPY sessions to {end} (every weekday; the live filters for event days, Fridays and "
         "expiry weeks are not applied to either side). The band at a half-hour mark: max(open, prior close) x (1 + m) "
         "above, min(open, prior close) x (1 - m) below, m the average absolute move from the open to that mark over "
         f"the 14 sessions before (median m at 10:00: {st.median(r['band'] for r in band.values()):.2%}). The contract "
         "is the same-day option nearest 0.35 delta at the entry minute. Cells: average / without the best one / "
         "without the best two, share above zero (trades). Months split on SPY's one-month return the evening before.",
         "", "## 1. The stock first: SPY from the entry to 15:45, signed the trade's way", "",
         "| entry | " + " | ".join(sp) + " |", "|---|" + "---|" * len(sp)]
    for name, rs in groups.items():
        cells = []
        for f in sp.values():
            xs = [r["stock"] for r in rs if f(r)]
            cells.append(f"{sum(x > 0 for x in xs) / len(xs):.0%} right, {st.mean(xs):+.2%} ({len(xs)})" if xs else "n/a (0)")
        L.append(f"| {name} | " + " | ".join(cells) + " |")
    L.append("")
    for cost in COSTS:
        L += [f"## 2. Entries, live exit, {COST_NAME[cost]}", "", "| entry | " + " | ".join(sp) + " | hold to 15:45, all |",
              "|---|" + "---|" * (len(sp) + 1)]
        for name, rs in groups.items():
            L.append(f"| {name} | " + " | ".join(cell([r[cost]["live"] for r in rs if f(r)]) for f in sp.values())
                     + f" | {cell([r[cost]['hold'] for r in rs])} |")
        L.append("")
    for label, rs in (("our entry", list(ours.values())), ("the band at 10:00", list(band.values()))):
        for cost in ("cent", "5pct"):
            L += [f"## 3. Exits on {label}, {COST_NAME[cost]}", "", "| exit | " + " | ".join(sp) + " |",
                  "|---|" + "---|" * len(sp)]
            for rule, text in EXITS.items():
                L.append(f"| {text} | " + " | ".join(cell([r[cost][rule] for r in rs if f(r)]) for f in sp.values()) + " |")
            L.append("")
        hit = [r for r in rs if r["stop"]["vwap"]]
        L += [f"The VWAP stop was hit on {len(hit)} of {len(rs)} of these trades; the band-or-VWAP stop on "
              f"{sum(1 for r in rs if r['stop']['band'])}.", ""]
    L += ["## 4. As an account ($500, one contract for up to half the ledger)", "",
          "| entry and exit | cost | trades (skipped) | end | worst fall |", "|---|---|---|---|---|"]
    for name, rs, rule in (("ours, live exit", list(ours.values()), "live"),
                           ("ours, live plus the VWAP stop", list(ours.values()), "live_vwap"),
                           ("the band at 10:00, live exit", list(band.values()), "live"),
                           ("the band at 10:00, the paper's stop", list(band.values()), "band")):
        for cost in ("cent", "5pct"):
            taken, skipped, eq, worst = account(sorted(rs, key=lambda r: r["day"]), cost, rule)
            L.append(f"| {name} | {COST_NAME[cost]} | {taken} ({skipped}) | ${eq:,.0f} | {worst:.0%} |")
    L += ["", "## 5. The bar (written 2026-12-11 before the run)", "",
          "The band entry or the VWAP exit replaces the live one on the shadow ledger only if it is better by 10 points "
          "or more without its best two in rising and in falling months, with 60 or more trades in each arm.", ""]

    def w2(rs, cost, rule, f):
        return drop([r[cost][rule] for r in rs if f(r)], 2)

    o, b = list(ours.values()), list(band.values())
    tests = [("the band entry at 10:00 against ours (both on the live exit)", b, "live", o, "live")]
    for rule in ("vwap", "band", "live_vwap"):
        tests.append((f"exit '{EXITS[rule]}' against the live exit, on our entry", o, rule, o, "live"))
    for name, rs_new, rule_new, rs_old, rule_old in tests:
        for cost in ("cent", "5pct"):
            gain = {k: w2(rs_new, cost, rule_new, sp[k]) - w2(rs_old, cost, rule_old, sp[k])
                    for k in ("rising months", "falling months")}
            ok = min(len(rs_new), len(rs_old)) >= 60 and all(g >= 0.10 for g in gain.values())
            L.append(f"- {name}, {COST_NAME[cost]}: {len(rs_new)} against {len(rs_old)} trades; without the best two, "
                     f"rising months {gain['rising months']:+.0%} points, falling months "
                     f"{gain['falling months']:+.0%} points. {'PASSES' if ok else 'Fails'}.")
    L.append("")
    OUT.write_text("\n".join(L))
    print("\n".join(L))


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
