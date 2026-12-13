"""SUNDAY_TESTS 92: what the gates keep out (descriptive; nothing changes from it alone).

For each real ledger: the stored signals of its rule on real option prices, sorted by the first live gate that would
have kept the ledger out that day (event day, weekday, expiry week, the SMH switch), beside the ones let through.
Then the live record: every shadow signal since the ledgers started, and whether a real order went with it.

    python -m zoh.research.gates      # reads bandentry.json, opengate.json, gapdown.json, trades.csv, unfilled.csv
"""
import csv
import json
import statistics as st
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ..alpaca import Alpaca
from ..realopt import daily_raw
from ..strategy import opex_week
from .lasthalf import drop
from .opendrive import macro_days

ROOT = Path(__file__).resolve().parents[2]
R = ROOT / "journal/research"
OUT = R / "GATES.md"
DATA = R / "gates.json"
LEDGERS = ("nvda_gapdown_put", "spy_open_drive", "spy_open_drive_put", "stock_open_drive")


def gate(day, weekdays, events, non_event=True, skip_opex=True):
    """The first live filter that fails on a day, in the order strategy.passes_filters checks them, or None."""
    d = date.fromisoformat(day)
    if non_event and events.get(day):
        return "event day"
    if weekdays is not None and d.weekday() not in weekdays:
        return "weekday"
    if skip_opex and opex_week(d):
        return "expiry week"
    return None


def cell(xs):
    if not xs:
        return "n/a (0)"
    return f"{st.mean(xs):+.0%} / {drop(xs, 1):+.0%} / {drop(xs, 2):+.0%}, {sum(x > 0 for x in xs) / len(xs):.0%} ({len(xs)})"


def table(title, groups, last3, note=""):
    sp = {"all": lambda t: True, "last 3 months": lambda t: t["day"] >= last3,
          "rising months": lambda t: t["m1"] >= 0, "falling months": lambda t: t["m1"] < 0}
    L = [f"### {title}", ""] + ([note, ""] if note else []) + ["| days | " + " | ".join(sp) + " |",
                                                                "|---|" + "---|" * len(sp)]
    for name, ts in groups.items():
        L.append(f"| {name} | " + " | ".join(cell([t["ret"] for t in ts if f(t)]) for f in sp.values()) + " |")
    return L + [""]


def main():
    api = Alpaca()
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    spy = daily_raw(api, "SPY", date(2023, 12, 1), end)
    closes = [c for _, _, c in spy]
    m1 = {spy[i][0].isoformat(): closes[i - 1] / closes[i - 22] - 1 for i in range(22, len(spy))}
    smh_bars = daily_raw(api, "SMH", date(2023, 12, 1), end)
    smh, cs = {}, [c for _, _, c in smh_bars]
    for i in range(20, len(smh_bars)):                       # the state the evening before each session
        smh[smh_bars[i][0].isoformat()] = "below" if cs[i - 1] < st.mean(cs[i - 20:i]) else "above"
    events = macro_days()
    last_day = spy[-1][0]
    last3 = (last_day - timedelta(days=91)).isoformat()
    order = ("let through", "event day", "weekday", "expiry week")
    L = ["# SUNDAY_TESTS 92: what the gates keep out", "",
         "Descriptive (owner, 2026-12-10: \"you seem to have bought nothing\"). Cells: average / without the best one / "
         "without the best two, share above zero (trades), each rule's live exit on real option prices. A day is "
         "counted under the first filter that fails, in the order the bot checks them.", "",
         "## 1. The rules' stored history, sorted by the gate", ""]
    out = {}

    band = json.loads((R / "bandentry.json").read_text())
    sessions = band["sessions"]
    ours = [r for r in band["rows"] if r["tag"] == "ours"]
    for variant, kind, cost in (("spy_open_drive", "call", "cent"), ("spy_open_drive", "call", "5pct"),
                                ("spy_open_drive_put", "put", "cent"), ("spy_open_drive_put", "put", "5pct")):
        groups = {k: [] for k in order}
        for r in ours:
            if r["kind"] == kind:
                groups[gate(r["day"], [0, 1, 2, 3], events) or "let through"].append(
                    {"day": r["day"], "m1": r["m1"], "ret": r[cost]["live"]})
        n = sum(len(v) for v in groups.values())
        out[f"{variant}|{cost}"] = {k: [t["ret"] for t in v] for k, v in groups.items()}
        L += table(f"{variant}, {'a cent a leg' if cost == 'cent' else '5% a side'}", groups, last3,
                   f"{n} signals (SPY 0.5% {'above' if kind == 'call' else 'below'} its open at 10:00) on {sessions} "
                   f"sessions to {band['through']}: no signal on {1 - n / sessions:.0%} of them.")

    og = json.loads((R / "opengate.json").read_text())["rows"]
    groups = {k: [] for k in order[:1] + ("let through, SMH below its average (real)",
                                           "let through, SMH above it (shadow only)") + order[1:]}
    for r in og:
        if r["sym"] not in ("NVDA", "TSLA") or not r.get("d35"):
            continue
        g = gate(r["day"], [0, 2], events) or "let through"
        t = {"day": r["day"], "m1": m1.get(r["day"], 0.0), "ret": r["d35"]["exits"]["hold"]}
        groups[g].append(t)
        if g == "let through":
            groups["let through, SMH below its average (real)" if smh.get(r["day"]) == "below"
                   else "let through, SMH above it (shadow only)"].append(t)
    out["stock_open_drive|10pct"] = {k: [t["ret"] for t in v] for k, v in groups.items()}
    L += table("stock_open_drive, 10% a side", groups, (date.fromisoformat(max(r["day"] for r in og))
                                                         - timedelta(days=91)).isoformat(),
               f"NVDA or TSLA 0.8% above the open at 10:00, the 0.35-delta call held to the time exit; stored to "
               f"{max(r['day'] for r in og)} (opengate.json), every weekday. The live rule takes Mondays and "
               "Wednesdays outside event days and expiry weeks, with real money only after an evening with SMH below "
               "its 20-day average.")

    gd = [r for r in json.loads((R / "gapdown.json").read_text())
          if r["sym"] == "NVDA" and r["gap"] < 0 and r["move10"] <= -0.001 and r.get("picks", {}).get("d0.40")]
    traded, kept = "a same-day expiry (the bot trades these)", "a later expiry (kept out: no same-day contract)"
    groups = {traded: [], kept: []}
    for r in gd:
        groups[traded if r["dte"] == 0 else kept].append(
            {"day": r["day"], "m1": m1.get(r["day"], 0.0), "ret": r["picks"]["d0.40"]["exits"]["take3"]})
    out["nvda_gapdown_put|10pct"] = {k: [t["ret"] for t in v] for k, v in groups.items()}
    L += table("nvda_gapdown_put, 10% a side", groups,
               (date.fromisoformat(max(r["day"] for r in gd)) - timedelta(days=91)).isoformat(),
               f"Any NVDA gap down with the stock 0.1% under its open at 10:00, the 0.40-delta put, out at 3x or the "
               f"time exit; stored to {max(r['day'] for r in gd)} (gapdown.json). The rule has no weekday or event "
               "filter of its own, but the bot only trades a single stock on a day it has a same-day expiry (NVDA: "
               "Mondays, Wednesdays and Fridays since 2026-01-26, Fridays before). Beyond that its ledger is kept "
               "out by the price of the contract (item 90), a report window, an unfilled order or the pause after "
               "five losses in a row.")

    L += ["## 2. The live record: every shadow signal of the four ledgers and whether a real order went with it", "",
          "| day | ledger | contract | shadow | real | why no real order |", "|---|---|---|---|---|---|"]
    unfilled = {(r["date"], r["variant"]) for r in csv.DictReader((ROOT / "journal/unfilled.csv").open())}
    paused = {(r["date"], r["variant"]) for r in csv.DictReader((ROOT / "journal/ledger_equity.csv").open())
              if r["paused"] == "1"}
    pairs = {}
    for r in csv.DictReader((ROOT / "journal/trades.csv").open()):
        if r["variant"] in LEDGERS:
            pairs.setdefault((r["date"], r["variant"]), {})[r["mode"]] = r
    live = {"with": [], "without": []}
    for (day, variant), m in sorted(pairs.items()):
        s, real = m.get("shadow"), m.get("real")
        if not s:
            continue
        why = ""
        if not real:
            why = ("the order was cancelled unfilled" if (day, variant) in unfilled
                   else "before the ledger started" if day < "2026-10-19"
                   else "the ledger was paused after five losses in a row" if (day, variant) in paused
                   else "SMH above its 20-day average (S1)" if variant == "stock_open_drive" and smh.get(day) == "above"
                   else "not recorded")
        live["with" if real else "without"].append(float(s["pnl_pct"]))
        L.append(f"| {day} | {variant} | {s['contract']} | {float(s['pnl_pct']):+.0%} | "
                 f"{format(float(real['pnl_pct']), '+.0%') + ' ($' + format(float(real['pnl']), '+.0f') + ')' if real else '-'}"
                 f" | {why} |")
    first = min(d for d, _ in pairs)
    n_sessions = sum(1 for d, _, _ in spy if d.isoformat() >= "2026-10-19")
    L += ["", f"{n_sessions} sessions from 2026-10-19 to {last_day}. Shadow signals with a real order: {cell(live['with'])}; "
              f"without one: {cell(live['without'])}. spy_open_drive_put has had no signal that passed its filters "
              f"since it started on 2026-11-06 (first row above: {first}).", ""]
    out["live"] = live
    OUT.write_text("\n".join(L))
    DATA.write_text(json.dumps(out))
    print("\n".join(L))


if __name__ == "__main__":
    main()
