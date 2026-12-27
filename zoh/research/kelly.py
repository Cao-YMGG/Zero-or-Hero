"""SUNDAY_TESTS 99: the ledger a one-contract rule needs (candidate C4, from Thorp's Kelly chapter; A3 of item 98).

A ledger variant buys one contract for up to half its $500 ledger. For a bet whose returns are known, the stake that
makes capital grow fastest is the fraction f* that maximises the average of log(1 + f * r); past a second fraction
growth is negative even with a positive average. This reads f* off the stored trades of STAKE.md and sets it beside
what one contract is of a ledger.

    python -m zoh.research.kelly      # reads entryminute.json, opengate.json, gapdown.json; needs SPY daily bars

The bar (written 2026-12-27 before the run with the month split): a larger paper ledger is proposed to the owner only
if some set, at the cost that fits its contract, has f* above zero without its best three in rising months and in
falling months.
"""
import json
import math
import statistics as st
from pathlib import Path

from ..alpaca import Alpaca
from .stake import load, month_returns

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "journal/research/KELLY.md"
DATA = ROOT / "journal/research/kelly.json"
BASES = (500, 1000, 2000, 5000)
PRESENT = {"spy_open_drive": 238, "stock_open_drive": 211, "nvda_gapdown_put": 310}   # ledgers on 2026-12-24
FITS = {"spy_open_drive and its put twin, 10:00, a cent a leg": True,
        "spy_open_drive and its put twin, 10:00, 10% a side": False,
        "stock_open_drive (NVDA, TSLA calls), 10% a side": True,
        "nvda_gapdown_put, 10% a side": True}


def growth(rets, f):
    """Average log growth a trade when the fraction f of capital is staked on each of `rets` (fractions made)."""
    return sum(math.log(max(1e-12, 1 + f * r)) for r in rets) / len(rets)


def kelly(rets, step=0.001):
    """(f*, fc): the growth-optimal fraction and the first fraction above it at which growth is zero or less.
    (0, 0) when the average is not above zero or there is nothing to stake on."""
    if not rets or st.mean(rets) <= 0:
        return 0.0, 0.0
    n = int(round(1 / step))
    best = max(range(0, n), key=lambda i: growth(rets, i * step))
    if best == 0:
        return 0.0, 0.0
    fc = next((i * step for i in range(best + 1, n) if growth(rets, i * step) <= 0), 1.0)
    return best * step, fc


def without_best(rets, n=3):
    return sorted(rets, reverse=True)[n:]


def account(trades, base):
    """The live rule from a ledger of `base`: one contract when it costs no more than half the ledger."""
    eq, peak, worst, taken, skipped = float(base), float(base), 0.0, 0, 0
    for t in trades:
        spend, r = t["legs"][0]
        if spend > eq / 2:
            skipped += 1
            continue
        taken += 1
        eq += spend * r
        peak = max(peak, eq)
        worst = min(worst, eq / peak - 1)
    return {"end": round(eq, 2), "worst": round(worst, 4), "taken": taken, "skipped": skipped}


def facts(trades):
    rets = [t["legs"][0][1] for t in trades]
    cost = st.median(t["legs"][0][0] for t in trades) if trades else float("nan")
    f, fc = kelly(rets)
    f3, fc3 = kelly(without_best(rets))
    return {"n": len(rets), "mean": round(st.mean(rets), 4) if rets else float("nan"),
            "mean_no3": round(st.mean(without_best(rets)), 4) if len(rets) > 3 else float("nan"),
            "lost90": round(sum(r <= -0.9 for r in rets) / len(rets), 3) if rets else float("nan"),
            "f": f, "fc": fc, "f_no3": f3, "fc_no3": fc3, "cost": round(cost, 2)}


def pct(x):
    return "n/a" if x != x else f"{x:+.0%}"


def main():
    sets = load(month_returns(Alpaca()))
    splits = {"all": lambda t: True, "rising months": lambda t: t["m1"] >= 0, "falling months": lambda t: t["m1"] < 0}
    L = ["# SUNDAY_TESTS 99: the ledger a one-contract rule needs", "",
         "Stored trades on real option prices (entryminute.json, opengate.json, gapdown.json), each rule's live exit, "
         "every stored signal whether a $500 ledger could afford it or not; the filters that keep a live ledger out "
         "on some days are not applied. f* is the fraction of the ledger that maximises the average log growth a "
         "trade; past the second fraction growth is negative. Months split on SPY's one-month return the evening "
         "before.", ""]
    out, proposal = {}, []
    for name, trades in sets.items():
        res = {k: facts([t for t in trades if f(t)]) for k, f in splits.items()}
        out[name] = {"facts": res}
        L += [f"## {name} ({len(trades)} trades, {trades[0]['day']} to {trades[-1]['day']})", "",
              "| | " + " | ".join(splits) + " |", "|---|" + "---|" * len(splits),
              "| trades | " + " | ".join(str(res[k]["n"]) for k in splits) + " |",
              "| average a trade / without the best three | " + " | ".join(
                  f"{pct(res[k]['mean'])} / {pct(res[k]['mean_no3'])}" for k in splits) + " |",
              "| trades that lost 90% or more | " + " | ".join(f"{res[k]['lost90']:.0%}" for k in splits) + " |",
              "| f* (growth turns negative at) | " + " | ".join(
                  f"{res[k]['f']:.1%} ({res[k]['fc']:.1%})" if res[k]["f"] else "0" for k in splits) + " |",
              "| f* without the best three | " + " | ".join(
                  f"{res[k]['f_no3']:.1%} ({res[k]['fc_no3']:.1%})" if res[k]["f_no3"] else "0" for k in splits) + " |",
              "| median contract | " + " | ".join(f"${res[k]['cost']:.0f}" for k in splits) + " |", ""]
        a = res["all"]
        key = next((k for k in PRESENT if name.startswith(k)), None)
        line = f"One median contract is {a['cost'] / 500:.0%} of a $500 ledger"
        if key:
            line += f" and {a['cost'] / PRESENT[key]:.0%} of the ${PRESENT[key]} this ledger held on 2026-12-24"
        if a["f"]:
            line += (f". At f* ({a['f']:.1%}) one contract needs a ledger of ${a['cost'] / a['f']:,.0f}, at half of f* "
                     f"${2 * a['cost'] / a['f']:,.0f}")
        if a["f_no3"]:
            line += (f"; without the best three (f* {a['f_no3']:.1%}) ${a['cost'] / a['f_no3']:,.0f} and "
                     f"${2 * a['cost'] / a['f_no3']:,.0f}")
        L += [line + ".", "", "| ledger at the start | end | worst fall | trades taken / skipped |", "|---|---|---|---|"]
        acc = {b: account(trades, b) for b in BASES}
        out[name]["accounts"] = acc
        for b in BASES:
            x = acc[b]
            L.append(f"| ${b:,} | ${x['end']:,.0f} ({x['end'] / b - 1:+.0%}) | {x['worst']:.0%} | "
                     f"{x['taken']} / {x['skipped']} |")
        L.append("")
        if FITS.get(name) and res["rising months"]["f_no3"] > 0 and res["falling months"]["f_no3"] > 0:
            f3 = min(res["rising months"]["f_no3"], res["falling months"]["f_no3"])
            proposal.append(f"{name}: a ledger of ${2 * a['cost'] / f3:,.0f} (one contract at half of the smaller "
                            f"month-type f*, {f3:.1%})")
    L += ["## The bar (written 2026-12-27 before the run with the month split)", "",
          "A larger paper ledger is proposed to the owner only if some set, at the cost that fits its contract (a cent "
          "a leg for SPY, 10% a side for the single stocks), has f* above zero without its best three in rising months "
          "and in falling months.", ""]
    for name in sets:
        r = out[name]["facts"]
        fits = "the cost that fits" if FITS.get(name) else "not the cost that fits this contract; shown for the bracket"
        L.append(f"- {name} ({fits}): without the best three, rising months f* "
                 f"{r['rising months']['f_no3']:.1%}, falling months f* {r['falling months']['f_no3']:.1%}.")
    L += ["", ("Met by: " + "; ".join(proposal) + "." if proposal else
               "Not met by any set: no proposal, the base stays $500, and no variant meets A3 of item 98 on these "
               "trades."), ""]
    OUT.write_text("\n".join(L))
    DATA.write_text(json.dumps({"sets": out, "proposal": proposal}, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    main()
