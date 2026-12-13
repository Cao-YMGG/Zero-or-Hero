"""SUNDAY_TESTS 90: the ledger stake rule as an account, on the stored trades of the three ledger rules.

A ledger variant buys one contract nearest its target delta when that costs no more than half its $500 ledger. Here
that rule runs as an account beside (a) one contract up to the whole ledger, (b) the nearest further-out contract the
half-ledger can buy (only where further-out prices are stored: nvda_gapdown_put) and (c) one contract of at most $100
with the ledger refilled to $500 once when it falls under the $50 dead line.

    python -m zoh.research.stake      # reads entryminute.json, opengate.json, gapdown.json; needs SPY daily bars
"""
import json
import statistics as st
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ..alpaca import Alpaca
from ..realopt import daily_raw

ROOT = Path(__file__).resolve().parents[2]
R = ROOT / "journal/research"
OUT = R / "STAKE.md"
DATA = R / "stake.json"
RULES = {"current": "one contract, up to half the ledger (live)", "whole": "(a) one contract, up to the whole ledger",
         "further": "(b) the nearest further-out contract half the ledger buys",
         "fixed100": "(c) one contract of at most $100, one refill to $500"}


def month_returns(api):
    spy = daily_raw(api, "SPY", date(2023, 12, 1), datetime.now(timezone.utc) - timedelta(minutes=20))
    closes = [c for _, _, c in spy]
    return {spy[i][0].isoformat(): closes[i - 1] / closes[i - 22] - 1 for i in range(22, len(spy))}


def load(m1):
    """{set name: [trade]}; a trade: day, m1, and `legs`: [(cost of one contract in $, fraction made)], nearest
    target delta first, further out after it."""
    sets = {}
    em = [r for r in json.loads((R / "entryminute.json").read_text())["rows"] if r["time"] == "10:00"]
    for cost, key in (("a cent a leg", "cent"), ("10% a side", "10pct")):
        slip = 0.0 if key == "cent" else 0.10
        sets[f"spy_open_drive and its put twin, 10:00, {cost}"] = [
            {"day": r["day"], "m1": r["m1"],
             "legs": [(max(r["px"] * (1 + slip), r["px"] + 0.01) * 100,
                       r[key]["take3" if r["kind"] == "call" else "trail"])]} for r in em]
    og = json.loads((R / "opengate.json").read_text())["rows"]
    sets["stock_open_drive (NVDA, TSLA calls), 10% a side"] = [
        {"day": r["day"], "m1": m1.get(r["day"], 0.0),
         "legs": [(max(r["d35"]["px"] * 1.10, r["d35"]["px"] + 0.01) * 100, r["d35"]["exits"]["hold"])]}
        for r in og if r["sym"] in ("NVDA", "TSLA") and r.get("d35")]
    gd = json.loads((R / "gapdown.json").read_text())
    sets["nvda_gapdown_put, 10% a side"] = [
        {"day": r["day"], "m1": m1.get(r["day"], 0.0),
         "legs": [(max(p["px"] * 1.10, p["px"] + 0.01) * 100, p["exits"]["take3"])
                  for p in (r["picks"].get(k) for k in ("d0.40", "d0.25", "d0.15")) if p]}
        for r in gd if r["sym"] == "NVDA" and r["gap"] < 0 and r["move10"] <= -0.001 and r.get("picks", {}).get("d0.40")]
    for trades in sets.values():
        trades.sort(key=lambda t: t["day"])
    return sets


def run(trades, rule):
    """The account under one stake rule: end, money put in, worst fall, trades taken and skipped, their results."""
    eq, put_in, peak, worst, taken, skipped, rets = 500.0, 500.0, 500.0, 0.0, 0, 0, []
    for t in trades:
        if rule == "fixed100" and eq < 50 and put_in == 500:
            eq, put_in, peak = 500.0, 1000.0, 500.0
        cap = eq if rule == "whole" else min(100.0, eq) if rule == "fixed100" else eq / 2
        legs = t["legs"] if rule == "further" else t["legs"][:1]
        leg = next(((spend, ret) for spend, ret in legs if spend <= cap), None)
        if not leg:
            skipped += 1
            continue
        taken += 1
        rets.append(leg[1])
        eq += leg[0] * leg[1]
        peak = max(peak, eq)
        worst = min(worst, eq / peak - 1)
    best3 = st.mean(sorted(rets, reverse=True)[3:]) if len(rets) > 3 else float("nan")
    return {"end": round(eq, 2), "put_in": put_in, "worst": round(worst, 4), "taken": taken, "skipped": skipped,
            "avg": round(st.mean(rets), 4) if rets else float("nan"), "no_best3": round(best3, 4)}


def main():
    sets = load(month_returns(Alpaca()))
    splits = {"all": lambda t: True, "rising months": lambda t: t["m1"] >= 0, "falling months": lambda t: t["m1"] < 0}
    L = ["# SUNDAY_TESTS 90: the ledger stake rule as an account", "",
         "Stored trades on real option prices (entryminute.json, opengate.json, gapdown.json), each rule's live exit, "
         "run in date order from $500. Cells: end of the account (money put in when a refill was used), worst fall, "
         "trades taken / skipped, average a trade taken and the same without its best three. The filters that keep a "
         "live ledger out on some days (weekday, event day, expiry week, the SMH switch) are not applied: this is the "
         "stake rule alone on every stored signal.", ""]
    out, verdicts = {}, []
    for name, trades in sets.items():
        L += [f"## {name} ({len(trades)} trades, {trades[0]['day']} to {trades[-1]['day']})", "",
              "| stake rule | " + " | ".join(splits) + " |", "|---|" + "---|" * len(splits)]
        rules = [r for r in RULES if r != "further" or any(len(t["legs"]) > 1 for t in trades)]
        res = {r: {k: run([t for t in trades if f(t)], r) for k, f in splits.items()} for r in rules}
        out[name] = res
        for r in rules:
            cells = []
            for k in splits:
                x = res[r][k]
                extra = f" of ${x['put_in']:,.0f} in" if x["put_in"] > 500 else ""
                cells.append(f"${x['end']:,.0f}{extra}, {x['worst']:.0%}, {x['taken']}/{x['skipped']}, "
                             f"{x['avg']:+.0%} / {x['no_best3']:+.0%}")
            L.append(f"| {RULES[r]} | " + " | ".join(cells) + " |")
        L.append("")
        for r in rules[1:]:
            ok = all(res[r][k]["end"] - (res[r][k]["put_in"] - 500) > res["current"][k]["end"]
                     and res[r][k]["worst"] >= res["current"][k]["worst"]
                     for k in ("rising months", "falling months")) \
                and res[r]["all"]["no_best3"] >= res["current"]["all"]["no_best3"]
            verdicts.append((name, r, ok))
    L += ["## The bar (written 2026-12-06 before the run)", "",
          "A stake rule replaces the current one only if its account ends higher (net of any refill) with a worst fall "
          "no deeper in rising and in falling months at both costs, and its average a trade without the best three is "
          "no worse.", ""]
    for name, r, ok in verdicts:
        L.append(f"- {name}: {RULES[r]}: {'passes on this set' if ok else 'fails'}.")
    L.append("")
    OUT.write_text("\n".join(L))
    DATA.write_text(json.dumps(out, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    main()
