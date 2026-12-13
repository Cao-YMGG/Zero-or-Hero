"""SUNDAY_TESTS 93: the last half hour on SPY same-day options (real minute prices).

Baltussen, Da, Lammers, Martens (JFE 2021) and Gao, Han, Li, Zhou (JFE 2018): the market's move from the previous
close to 15:30 (Gao: to 10:00) predicts its last half hour. Here: at 15:30 buy the same-day SPY option nearest 0.35
(and 0.50) delta in the signal's direction and sell it at 15:55. The stock move is reported first, the option after it
at the trade price, a cent a leg and 5% a side.

    python -m zoh.research.lasthalf            # fetch what is missing, then report
    python -m zoh.research.lasthalf --report   # report from the stored rows

SPY's minute bars are kept outside the repo (ZOH_CACHE, default .cache/ under the repo root) because items 93 and 94
read the same days; the per-day facts and option legs are stored in journal/research/lasthalf.json.
"""
import argparse
import gzip
import json
import math
import os
import statistics as st
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ..alpaca import DATA_URL, Alpaca, AlpacaError
from ..realopt import Y, daily_raw, implied_vol, occ
from ..strategy import ET, MARKET_OPEN, bs_delta
from .opendrive import macro_days

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "journal/research/lasthalf.json"
OUT = ROOT / "journal/research/LASTHALF.md"
CACHE = Path(os.environ.get("ZOH_CACHE", ROOT / ".cache"))
START = date(2024, 2, 1)
TARGETS = (0.35, 0.50)
M1000, M1530, M1555 = 30, 360, 385      # minutes after 09:30
COSTS = ("trade", "cent", "5pct")
COST_NAME = {"trade": "the trade price", "cent": "a cent a leg", "5pct": "5% of the price a side"}
THRESHOLDS = (0.003, 0.005, 0.008)


# --- data ----------------------------------------------------------------------------------------------------------

def minute_of(text):
    t = datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(ET)
    return t.date(), (t.hour * 60 + t.minute) - (MARKET_OPEN.hour * 60 + MARKET_OPEN.minute)


def spy_minutes(api, symbol="SPY", start=START):
    """{iso day: [[minute after 09:30, open, high, low, close, volume], ...]} for regular sessions, cached."""
    path = CACHE / f"{symbol.lower()}_minutes.json.gz"
    days = json.loads(gzip.decompress(path.read_bytes())) if path.exists() else {}
    first = date.fromisoformat(max(days)) if days else start
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    cur = first
    while cur <= end.date():
        nxt = min(cur + timedelta(days=21), end.date() + timedelta(days=1))
        a = datetime.combine(cur, MARKET_OPEN, ET)
        b = min(datetime.combine(nxt, MARKET_OPEN, ET), end.astimezone(ET))
        if a < b:
            fresh = {}
            for raw in api.stock_bars(symbol, a, b, feed="sip", adjustment="raw"):
                d, m = minute_of(raw["t"])
                if 0 <= m < 390:
                    fresh.setdefault(d.isoformat(), []).append([m, raw["o"], raw["h"], raw["l"], raw["c"], raw["v"]])
            days.update(fresh)
            print("minutes", cur, len(days), flush=True)
        cur = nxt
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_bytes(gzip.compress(json.dumps(days).encode()))
    return days


def full_session(bars):
    """False on half days (13:00 close): the minutes after 13:00 there are after-hours prints, a few percent of the
    morning's volume, and the same-day options have already expired."""
    late = [b[5] for b in bars if b[0] >= 360]
    mid = [b[5] for b in bars if 30 <= b[0] < 210]
    return len(late) >= 25 and bool(mid) and st.median(late) > 0.3 * st.median(mid)


def option_window(api, symbols, day, first, last):
    """{symbol: [(minute after 09:30, close), ...]} between two minutes of one session."""
    base = datetime.combine(day, MARKET_OPEN, ET)
    stamp = lambda m: (base + timedelta(minutes=m)).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    params = {"symbols": ",".join(symbols), "timeframe": "1Min", "start": stamp(first), "end": stamp(last),
              "limit": 10000}
    out = {}
    while True:
        page = api._request("GET", f"{DATA_URL}/v1beta1/options/bars", params) or {}
        for s, bars in (page.get("bars") or {}).items():
            out.setdefault(s, []).extend(bars)
        token = page.get("next_page_token")
        if not token:
            break
        params["page_token"] = token
    return {s: sorted((minute_of(b["t"])[1], b["c"]) for b in bars) for s, bars in out.items()}


def at(bars, minute, within=0):
    """Close of the first bar at `minute` or up to `within` minutes later (bars: [minute, ..., close] rows)."""
    for b in bars:
        if minute <= b[0] <= minute + within:
            return b
    return None


def option_legs(api, day, spot):
    """For each side and target delta: the contract nearest it at 15:30, its price then and at 15:55."""
    lo, hi = math.floor(spot * 0.988), math.ceil(spot * 1.012)
    grid = {occ("SPY", day, k, kind): (k, kind) for k in range(lo, hi + 1) for kind in ("call", "put")}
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


def collect(api, saved):
    minutes = spy_minutes(api)
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    spy = daily_raw(api, "SPY", START - timedelta(days=60), end)
    smh = {d: c for d, _, c in daily_raw(api, "SMH", START - timedelta(days=60), end)}
    order = [d for d, _, _ in spy]
    closes = {d: c for d, _, c in spy}
    events = macro_days()
    rows = {r["day"]: r for r in saved.get("rows", []) if r["opt"] and full_session(minutes.get(r["day"], []))}
    for i, (day, _, close) in enumerate(spy):
        iso = day.isoformat()
        bars = minutes.get(iso)
        if day < START or iso in rows or not bars or i < 22 or not full_session(bars):
            continue
        b10, b1530, b1555 = at(bars, M1000, 2), at(bars, M1530, 2), at(bars, M1555, 2)
        if not (b10 and b1530 and b1555):
            continue
        prev = order[i - 1]
        smh_days = [smh[d] for d in order[max(0, i - 20):i] if d in smh]
        first_half = [b for b in bars if b[0] < 30]
        row = {"day": iso, "prev": closes[prev], "open": bars[0][1], "p10": b10[4], "p1530": b1530[4],
               "p1555": b1555[4], "close": close,
               "fh": round((max(b[2] for b in first_half) - min(b[3] for b in first_half)) / bars[0][1], 5),
               "m1": round(closes[prev] / closes[order[i - 22]] - 1, 4),
               "smh": "below" if smh_days and smh_days[-1] < st.mean(smh_days) else "above",
               "events": events.get(iso, [])}
        try:
            row["opt"] = option_legs(api, day, b1530[4])
        except AlpacaError as e:
            print(day, "options failed:", e, flush=True)
            continue
        if not row["opt"]:                                          # no option prints stored for that half hour
            continue
        rows[iso] = row
        time.sleep(0.03)
        if len(rows) % 50 == 0:
            print(day, len(rows), flush=True)
            DATA.write_text(json.dumps({"rows": sorted(rows.values(), key=lambda r: r["day"])}))
    return {"rows": sorted(rows.values(), key=lambda r: r["day"])}


# --- the rule ------------------------------------------------------------------------------------------------------

def moves(rows):
    """Per row: the three reference moves, and the 20-day average absolute move of each (None while short)."""
    out = []
    for i, r in enumerate(rows):
        m = {"prev": r["p1530"] / r["prev"] - 1, "open": r["p1530"] / r["open"] - 1, "gao": r["p10"] / r["prev"] - 1}
        past = out[max(0, i - 20):i]
        m["avg20"] = ({k: st.mean(abs(p[k]) for p in past) for k in ("prev", "open", "gao")}
                      if len(past) == 20 else None)
        out.append(m)
    return out


def signals():
    """name -> (reference, threshold or 'avg20')."""
    sig = {}
    for ref, label in (("prev", "previous close to 15:30"), ("open", "open to 15:30")):
        for t in THRESHOLDS:
            sig[f"{label}, {t:.1%}"] = (ref, t)
        sig[f"{label}, its 20-day average"] = (ref, "avg20")
    for t in (0.0, 0.003, 0.005):
        sig[f"previous close to 10:00, {'any' if not t else format(t, '.1%')}"] = ("gao", t)
    return sig


def side(move, rule):
    """'call', 'put' or None for one day's moves under one signal."""
    ref, thr = rule
    if thr == "avg20":
        if not move["avg20"]:
            return None
        thr = move["avg20"][ref]
    x = move[ref]
    if abs(x) < thr or x == 0:
        return None
    return "call" if x > 0 else "put"


def ret(leg, cost):
    """Fraction made on one leg bought at 15:30 and sold at 15:55 under a cost."""
    px, out = leg["px"], leg["out"]
    if cost == "cent":
        px, out = px + 0.01, max(out - 0.01, 0.0)
    elif cost == "5pct":
        px, out = max(px * 1.05, px + 0.01), max(min(out * 0.95, out - 0.01), 0.0)
    return out / px - 1


def trades(rows, rule, target=35):
    """[(row, kind, leg, signed stock move 15:30-15:55, signed stock move 15:30-close)] for one signal."""
    out = []
    for r, m in zip(rows, moves(rows)):
        kind = side(m, rule)
        if not kind:
            continue
        sign = 1 if kind == "call" else -1
        out.append((r, kind, r["opt"].get(f"{kind}{target}"), sign * (r["p1555"] / r["p1530"] - 1),
                    sign * (r["close"] / r["p1530"] - 1)))
    return out


# --- report --------------------------------------------------------------------------------------------------------

def drop(xs, n):
    s = sorted(xs, reverse=True)
    return st.mean(s[n:]) if len(s) > n else float("nan")


def cell(xs):
    if not xs:
        return "n/a (0)"
    return f"{st.mean(xs):+.0%} / {drop(xs, 1):+.0%} / {drop(xs, 2):+.0%}, {sum(x > 0 for x in xs) / len(xs):.0%} ({len(xs)})"


def stock_cell(ts):
    if not ts:
        return "n/a (0)"
    xs = [t[3] for t in ts]
    return f"{sum(x > 0 for x in xs) / len(xs):.0%} right, {st.mean(xs) * 1e4:+.1f} bp ({len(xs)})"


def splits(last3):
    return {"all": lambda r: True, "last 3 months": lambda r: r["day"] >= last3,
            "rising months": lambda r: r["m1"] >= 0, "falling months": lambda r: r["m1"] < 0}


def account(ts, cost):
    eq, peak, worst, taken, skipped = 500.0, 500.0, 0.0, 0, 0
    for _, _, leg, _, _ in ts:
        if not leg:
            continue
        spend = (leg["px"] + 0.01 if cost == "cent" else max(leg["px"] * 1.05, leg["px"] + 0.01)) * 100
        if spend > eq / 2:
            skipped += 1
            continue
        taken += 1
        eq += spend * ret(leg, cost)
        peak = max(peak, eq)
        worst = min(worst, eq / peak - 1)
    return taken, skipped, eq, worst


def report(data):
    rows = data["rows"]
    first, end = rows[0]["day"], rows[-1]["day"]
    last3 = (date.fromisoformat(end) - timedelta(days=91)).isoformat()
    sp = splits(last3)
    sig = signals()
    L = ["# SUNDAY_TESTS 93: the last half hour on SPY same-day options (real minute prices)", "",
         f"{len(rows)} full SPY sessions, {first} to {end}. At 15:30 (the close of the 15:30 bar) a signal names a side; "
         "the same-day option nearest the target delta on that side is bought there and sold at the close of the "
         "15:55 bar. Months split on SPY's one-month return the evening before. Option cells: average / without the "
         "best one / without the best two, share above zero (trades).", "",
         "## 1. The stock first: SPY from 15:30 to 15:55, signed the signal's way", "",
         "| signal | " + " | ".join(sp) + " | to the close, all |", "|---|" + "---|" * (len(sp) + 1)]
    T = {name: trades(rows, rule) for name, rule in sig.items()}
    for name, ts in T.items():
        to_close = st.mean(t[4] for t in ts) * 1e4 if ts else float("nan")
        L.append(f"| {name} | " + " | ".join(stock_cell([t for t in ts if f(t[0])]) for f in sp.values())
                 + f" | {to_close:+.1f} bp |")
    every = [abs(r["p1555"] / r["p1530"] - 1) for r in rows]
    L += ["", f"For scale: SPY's average absolute move from 15:30 to 15:55 over these sessions is "
              f"{st.mean(every) * 1e4:.1f} bp, and its plain (unsigned by any signal) average is "
              f"{st.mean(r['p1555'] / r['p1530'] - 1 for r in rows) * 1e4:+.1f} bp.", ""]
    for target in (35, 50):
        T2 = {name: trades(rows, rule, target) for name, rule in sig.items()}
        for cost in COSTS:
            L += [f"## 2. The option nearest {target / 100:.2f} delta, {COST_NAME[cost]}", "",
                  "| signal | " + " | ".join(sp) + " |", "|---|" + "---|" * len(sp)]
            for name, ts in T2.items():
                L.append(f"| {name} | " + " | ".join(
                    cell([ret(t[2], cost) for t in ts if t[2] and f(t[0])]) for f in sp.values()) + " |")
            L.append("")
    legs = [r["opt"][k] for r in rows for k in ("call35", "put35") if k in r["opt"]]
    L += [f"The 0.35-delta contract cost a median ${st.median(l['px'] for l in legs):.2f} at 15:30 (so a cent a leg is "
          f"{0.02 / st.median(l['px'] for l in legs):.1%} of it a round trip); {sum(l['stale'] for l in legs)} of "
          f"{len(legs)} legs had no print in 15:55-15:58 and were sold at their last print before it.", ""]

    head = "previous close to 15:30, 0.5%"
    gao = "previous close to 10:00, any"
    L += ["## 3. The cuts written beforehand (stock move; option at 0.35 delta, a cent a leg)", ""]
    fh = sorted(r["fh"] for r in rows)
    t1, t2 = fh[len(fh) // 3], fh[2 * len(fh) // 3]
    cuts = {"first half hour's range: lowest third": lambda r: r["fh"] < t1,
            "first half hour's range: middle third": lambda r: t1 <= r["fh"] < t2,
            "first half hour's range: highest third": lambda r: r["fh"] >= t2,
            "event day (FOMC, CPI, jobs)": lambda r: bool(r["events"]),
            "no event": lambda r: not r["events"],
            "SMH below its 20-day average the evening before": lambda r: r["smh"] == "below",
            "SMH above it": lambda r: r["smh"] == "above"}
    for name in (head, gao):
        L += [f"**{name}**", "", "| days | stock | option |", "|---|---|---|"]
        for label, f in cuts.items():
            ts = [t for t in T[name] if f(t[0])]
            L.append(f"| {label} | {stock_cell(ts)} | {cell([ret(t[2], 'cent') for t in ts if t[2]])} |")
        L.append("")
    both = [(r, k, leg, a, b) for (r, k, leg, a, b), m in
            ((t, mv) for t, mv in zip(trades(rows, ("prev", 0.0)), [m for m in moves(rows) if m["prev"] != 0]))
            if (m["gao"] > 0) == (m["prev"] > 0) and abs(m["prev"]) >= 0.005]
    L += [f"Both agree (previous close to 10:00 and to 15:30 the same way, the latter 0.5% or more): "
          f"{stock_cell(both)}; option {cell([ret(t[2], 'cent') for t in both if t[2]])}.", ""]

    L += ["## 4. As an account ($500, one contract nearest 0.35 delta for up to half the ledger)", "",
          "| signal | cost | trades (skipped) | end | worst fall |", "|---|---|---|---|---|"]
    for name in (head, "open to 15:30, 0.5%", gao):
        for cost in ("cent", "5pct"):
            taken, skipped, eq, worst = account(T[name], cost)
            L.append(f"| {name} | {COST_NAME[cost]} | {taken} ({skipped}) | ${eq:,.0f} | {worst:.0%} |")
    L += ["", f"SPY held over the same span (price only): {rows[-1]['close'] / rows[0]['open'] - 1:+.0%}.", "",
          "## 5. The bar (written 2026-12-11 before the run)", "",
          "A shadow challenger only if the option result at a cent a leg without its best two is above zero in rising "
          "months, in falling months and over the last 3 months, with 60 or more trades.", ""]
    passed = []
    for target in (35, 50):
        for name, rule in sig.items():
            ts = [t for t in trades(rows, rule, target) if t[2]]
            w2 = {k: drop([ret(t[2], "cent") for t in ts if f(t[0])], 2) for k, f in sp.items()}
            ok = len(ts) >= 60 and all(w2[k] > 0 for k in ("last 3 months", "rising months", "falling months"))
            if ok:
                passed.append(f"{name} at {target / 100:.2f} delta")
            L.append(f"- {name}, {target / 100:.2f} delta: {len(ts)} trades; without the best two: last 3 months "
                     f"{w2['last 3 months']:+.0%}, rising {w2['rising months']:+.0%}, falling "
                     f"{w2['falling months']:+.0%}. {'PASSES' if ok else 'Fails'}.")
    L += ["", f"{len(passed)} of {2 * len(sig)} signal-and-delta pairs pass"
              + (": " + "; ".join(passed) + "." if passed else "."), "",
          "## 6. Seen on the side, after the run: the other side of the same signals", "",
          "Not part of the bar and not a result: these rows were looked at only because the stock table came out "
          "below 50%. The option on the side against the signal, a cent a leg.", "",
          "| signal against | delta | " + " | ".join(sp) + " |", "|---|---|" + "---|" * len(sp)]
    for name in (head, "open to 15:30, 0.5%", "previous close to 10:00, 0.5%"):
        for target in (35, 50):
            legs = [(r, r["opt"].get(("put" if kind == "call" else "call") + str(target)))
                    for r, kind, _, _, _ in trades(rows, sig[name])]
            L.append(f"| {name} | {target / 100:.2f} | " + " | ".join(
                cell([ret(leg, "cent") for r, leg in legs if leg and f(r)]) for f in sp.values()) + " |")
    L += ["", "By year, SPY's signed 15:30-15:55 move after 0.5% from the previous close: " + "; ".join(
        f"{y} {sum(t[3] > 0 for t in ts) / len(ts):.0%} right, {st.mean(t[3] for t in ts) * 1e4:+.1f} bp ({len(ts)})"
        for y, ts in sorted({y: [t for t in T[head] if t[0]["day"][:4] == y]
                             for y in {t[0]["day"][:4] for t in T[head]}}.items())) + ".", ""]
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
