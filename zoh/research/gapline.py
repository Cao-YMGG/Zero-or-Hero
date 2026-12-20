"""SUNDAY_TESTS 91: T7's gap line measured at the open, on the stored upgrades with real option prices.

The sniper is named before the open and catalyst_open buys at 09:31 whatever the opening gap was. Here the stored
strict upgrades on our own names (exits.json: the 0.10-delta call bought at 09:31, 10% a side) are split by the gap at
the open, by the gap net of the stock's sector ETF over the same open, and by how far the stock moved between 08:30
and the open.

    python -m zoh.research.gapline
"""
import json
import statistics as st
from datetime import date, datetime, time as dtime, timedelta, timezone
from pathlib import Path

from ..alpaca import Alpaca, AlpacaError
from ..realopt import daily_raw
from ..strategy import ET
from .lasthalf import drop

ROOT = Path(__file__).resolve().parents[2]
R = ROOT / "journal/research"
OUT = R / "GAPLINE.md"
DATA = R / "gapline.json"
SECTOR = {"AMD": "SMH", "ARM": "SMH", "MU": "SMH", "INTC": "SMH", "AVGO": "SMH", "QCOM": "SMH", "NVDA": "SMH",
          "NFLX": "XLC", "META": "XLC", "GOOGL": "XLC", "COIN": "XLF", "TSLA": "XLY", "AMZN": "XLY", "UBER": "XLI"}
RULE = "trail1.5x"          # catalyst_open's live exit (trail arms at 1.5x, 40% giveback), sold on day one


def cell(xs):
    if not xs:
        return "n/a (0)"
    pct = lambda x: "n/a" if x != x else f"{x:+.0%}"  # one or two events: nothing left without the best
    return f"{st.mean(xs):+.0%} / {pct(drop(xs, 1))} / {pct(drop(xs, 2))}, {sum(x > 0 for x in xs) / len(xs):.0%} ({len(xs)})"


def collect(api):
    events = [e for e in json.loads((R / "exits.json").read_text())
              if e["study"] == "upgrade" and e["kind"] == "call" and e["picks"].get("d0.10")]
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    syms = sorted({e["sym"] for e in events} | {SECTOR.get(e["sym"], "XLK") for e in events} | {"SPY"})
    daily = {s: daily_raw(api, s, date(2023, 12, 1), end) for s in syms}
    idx = {s: {d.isoformat(): i for i, (d, _, _) in enumerate(bars)} for s, bars in daily.items()}

    def gap(sym, day):
        i = idx[sym].get(day)
        return daily[sym][i][1] / daily[sym][i - 1][2] - 1 if i else None

    spy = daily["SPY"]
    rows = []
    for e in events:
        day, sym = e["day"], e["sym"]
        i = idx[sym].get(day)
        if not i:
            continue
        d, o, c = daily[sym][i]
        prev = daily[sym][i - 1][2]
        j = idx["SPY"][day]
        at830 = None
        try:
            t = datetime.combine(d, dtime(8, 30), ET)
            bars = api.stock_bars(sym, t - timedelta(minutes=30), t, feed="sip", adjustment="raw")
            at830 = bars[-1]["c"] if bars else None
        except AlpacaError:
            pass
        etf = SECTOR.get(sym, "XLK")
        p = e["picks"]["d0.10"]
        rows.append({"day": day, "sym": sym, "headline": e["headline"], "gap": round(o / prev - 1, 5),
                     "etf": etf, "etf_gap": round(gap(etf, day) or 0.0, 5),
                     "at830": round(at830 / prev - 1, 5) if at830 else None, "oc": round(c / o - 1, 5),
                     "m1": round(spy[j - 1][2] / spy[j - 22][2] - 1, 4), "px": p["px"],
                     "ret": p["exits_10"][RULE], "hold": p["exits_10"]["hold"]})
    return rows


def main():
    rows = collect(Alpaca())
    DATA.write_text(json.dumps(rows))
    last3 = (date.fromisoformat(max(r["day"] for r in rows)) - timedelta(days=91)).isoformat()
    sp = {"all": lambda r: True, "last 3 months": lambda r: r["day"] >= last3,
          "rising months": lambda r: r["m1"] >= 0, "falling months": lambda r: r["m1"] < 0}

    def table(title, groups):
        L = [f"## {title}", "", "| group | stock, open to close | " + " | ".join(sp) + " | held to the day's end, all |",
             "|---|---|" + "---|" * (len(sp) + 1)]
        for name, f in groups.items():
            rs = [r for r in rows if f(r)]
            stock = f"{st.mean(r['oc'] for r in rs):+.2%}, {sum(r['oc'] > 0 for r in rs) / len(rs):.0%} up" if rs else "n/a"
            L.append(f"| {name} | {stock} | " + " | ".join(cell([r["ret"] for r in rs if g(r)]) for g in sp.values())
                     + f" | {cell([r['hold'] for r in rs])} |")
        return L + [""]

    net = lambda r: r["gap"] - r["etf_gap"]
    drift = lambda r: r["gap"] - r["at830"] if r["at830"] is not None else None
    L = ["# SUNDAY_TESTS 91: T7's gap line measured at the open", "",
         f"{len(rows)} strict pre-market upgrades on our own names, {min(r['day'] for r in rows)} to "
         f"{max(r['day'] for r in rows)} (exits.json): the 0.10-delta call bought at 09:31, 10% a side, catalyst_open's "
         "live exit (trail armed at 1.5x, 40% giveback) sold on day one. Cells: average / without the best one / "
         "without the best two, share above zero (events). Months split on SPY's one-month return the evening before.",
         ""]
    L += table("By the gap at the open", {"under 1.5%": lambda r: r["gap"] < 0.015,
                                          "1.5% to 3%": lambda r: 0.015 <= r["gap"] < 0.03,
                                          "over 3%": lambda r: r["gap"] >= 0.03,
                                          "inside T7's weak line (under 1.5%)": lambda r: r["gap"] < 0.015,
                                          "past it (1.5% or more)": lambda r: r["gap"] >= 0.015,
                                          "inside the heavy line (under 3%)": lambda r: r["gap"] < 0.03})
    L += table("By the gap net of the sector ETF's own gap", {"under 1.5%": lambda r: net(r) < 0.015,
                                                              "1.5% to 3%": lambda r: 0.015 <= net(r) < 0.03,
                                                              "over 3%": lambda r: net(r) >= 0.03})
    L += table("By the change from 08:30 to the open (points of gap)",
               {"fell back or flat (under +0.25)": lambda r: drift(r) is not None and drift(r) < 0.0025,
                "+0.25 to +1": lambda r: drift(r) is not None and 0.0025 <= drift(r) < 0.01,
                "+1 or more": lambda r: drift(r) is not None and drift(r) >= 0.01,
                "no 08:00-08:30 print": lambda r: drift(r) is None})
    inside = [r for r in rows if r["gap"] < 0.015]
    past = [r for r in rows if r["gap"] >= 0.015]
    w2 = lambda rs, f: drop([r["ret"] for r in rs if f(r)], 2)
    gaps = {k: w2(inside, sp[k]) - w2(past, sp[k]) for k in ("rising months", "falling months")}
    enough = all(len([r for r in rs if sp[k](r)]) >= 30 for rs in (inside, past)
                 for k in ("rising months", "falling months"))
    L += ["## The bar (written 2026-12-08 before the run)", "",
          "catalyst_open skips an entry past T7's line only if the past-the-line group is worse than the inside group "
          "by 10 points or more without its best two in rising and in falling months, with 30 or more events in each "
          "group.", "",
          f"Inside the 1.5% line {len(inside)} events, past it {len(past)}; rising months "
          f"{len([r for r in inside if r['m1'] >= 0])} against {len([r for r in past if r['m1'] >= 0])}, falling "
          f"{len([r for r in inside if r['m1'] < 0])} against {len([r for r in past if r['m1'] < 0])}. Inside minus "
          f"past, without the best two: rising months {gaps['rising months']:+.0%} points, falling months "
          f"{gaps['falling months']:+.0%} points. {'Counts reach 30 in each cell.' if enough else 'The counts do not reach 30 in each cell, so the bar cannot be met on this sample.'}",
          ""]
    OUT.write_text("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
