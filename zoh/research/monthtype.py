"""SUNDAY_TESTS 96: the month type as a condition on spy_open_drive and nvda_gapdown_put, on years it was not found on.

On stored option prices (2024-02 on) spy_open_drive's entry paid in falling months only and nvda_gapdown_put in rising
months only (GATES.md, BANDENTRY.md), on 17 and 12 trades on the losing side. Before 2024-02 there are no option
prices, so this reads the stock: what each rule's contract needs from 10:00 to 15:45, by SPY's one-month return the
evening before, 2016-01 to 2024-01, with the option years beside it.

    python -m zoh.research.monthtype
"""
import json
import statistics as st
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

from ..alpaca import DATA_URL, Alpaca
from ..strategy import ET

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "journal/research/MONTHTYPE.md"
DATA = ROOT / "journal/research/monthtype.json"
START, SPLIT = date(2016, 1, 4), "2024-02-01"       # option prices start on SPLIT: before it is "not found on"
RULES = {"SPY": {"name": "spy_open_drive's entry: SPY 0.5% or more from its open at 10:00", "need": 0.005,
                 "better": "falling"},
         "NVDA": {"name": "nvda_gapdown_put's entry: NVDA gap down and 0.1% or more under its open at 10:00",
                  "need": 0.01, "better": "rising"}}


def daily(api, sym, start, end):
    """[(iso day, open, close)], split-adjusted so a gap across a split date is a real gap."""
    params = {"symbols": sym, "timeframe": "1Day", "start": start.isoformat(), "end": end.isoformat(),
              "feed": "sip", "limit": 10000, "adjustment": "split"}
    out = []
    for page in api._paged(f"{DATA_URL}/v2/stocks/bars", params, "bars"):
        out.extend((page or {}).get(sym, []))
    return [(datetime.fromisoformat(b["t"].replace("Z", "+00:00")).astimezone(ET).date().isoformat(), b["o"], b["c"])
            for b in out]


def quarter_hours(api, sym, start, end):
    """{iso day: (open, price at 10:00, price at 15:45)} from 15-minute bars of the regular session."""
    out, cur = {}, start
    while cur < end.date():
        nxt = min(cur + timedelta(days=180), end.date())
        a = datetime.combine(cur, datetime.min.time(), ET)
        b = min(datetime.combine(nxt, datetime.min.time(), ET), end.astimezone(ET))
        day = {}
        for raw in api.stock_bars(sym, a, b, timeframe="15Min", feed="sip", adjustment="raw"):
            t = datetime.fromisoformat(raw["t"].replace("Z", "+00:00")).astimezone(ET)
            day.setdefault(t.date().isoformat(), {})[(t.hour, t.minute)] = raw
        for iso, bars in day.items():
            if (9, 30) in bars and (9, 45) in bars and (15, 30) in bars:
                out[iso] = (bars[(9, 30)]["o"], bars[(9, 45)]["c"], bars[(15, 30)]["c"])
        cur = nxt
    return out


def signals(sym, days, intraday, m1):
    """[{day, m1, move}]: move is the stock's 10:00-15:45 move signed the trade's way."""
    rows = []
    for i, (iso, o_daily, _) in enumerate(days):
        if i == 0 or iso not in intraday or iso not in m1:
            continue
        o, p10, p1545 = intraday[iso]
        first = p10 / o - 1
        if sym == "SPY":
            if abs(first) < 0.005:
                continue
            sign = 1 if first > 0 else -1
        else:
            if not (o_daily < days[i - 1][2] and first <= -0.001):
                continue
            sign = -1
        rows.append({"day": iso, "m1": m1[iso], "move": round(sign * (p1545 / p10 - 1), 5)})
    return rows


def tally(rows, need):
    if not rows:
        return None
    xs = [r["move"] for r in rows]
    return {"n": len(xs), "mean": st.mean(xs), "share": sum(x >= need for x in xs) / len(xs),
            "right": sum(x > 0 for x in xs) / len(xs)}


def show(t):
    return "n/a (0)" if not t else f"{t['share']:.0%} reach it, {t['mean']:+.2%} mean, {t['right']:.0%} right ({t['n']})"


def main():
    api = Alpaca()
    end = datetime.now(timezone.utc) - timedelta(minutes=20)
    spy = daily(api, "SPY", START - timedelta(days=45), end)
    closes = [c for _, _, c in spy]
    m1 = {spy[i][0]: closes[i - 1] / closes[i - 22] - 1 for i in range(22, len(spy))}
    L = ["# SUNDAY_TESTS 96: the month type on the two directional ledgers, on years it was not found on", "",
         "Stock moves only: 15-minute bars, the move from 10:00 to 15:45 signed the trade's way, and the share of "
         "signal days it reaches what the contract needs (SPY 0.5%, NVDA 1%). Rising and falling months on SPY's "
         "one-month return the evening before. Before 2024-02 no option prices exist, so those years were not part "
         "of what the month-type pattern was seen on.", ""]
    out = {}
    for sym, rule in RULES.items():
        days = spy if sym == "SPY" else daily(api, sym, START - timedelta(days=5), end)
        rows = signals(sym, days, quarter_hours(api, sym, START, end), m1)
        out[sym] = rows
        old = [r for r in rows if r["day"] < SPLIT]
        new = [r for r in rows if r["day"] >= SPLIT]
        better, other = rule["better"], "rising" if rule["better"] == "falling" else "falling"
        pick = {"rising": lambda r: r["m1"] >= 0, "falling": lambda r: r["m1"] < 0}
        L += [f"## {rule['name']}", "",
              f"On option prices the better month type was **{better}**. Needed move: {rule['need']:.1%}.", "",
              "| years | rising months | falling months |", "|---|---|---|"]
        spans = [("2016-01 to 2024-01 (not found on)", old), ("2024-02 on (the option years)", new)]
        spans += [(y, [r for r in old if r["day"][:4] == y]) for y in sorted({r["day"][:4] for r in old})]
        years_for, years_counted = 0, 0
        for label, rs in spans:
            t = {k: tally([r for r in rs if f(r)], rule["need"]) for k, f in pick.items()}
            L.append(f"| {label} | {show(t['rising'])} | {show(t['falling'])} |")
            if len(label) == 4 and t["rising"] and t["falling"] and min(t["rising"]["n"], t["falling"]["n"]) >= 5:
                years_counted += 1
                years_for += (t[better]["share"] - t[other]["share"] >= 0.05 and t[better]["mean"] > t[other]["mean"])
        t = {k: tally([r for r in old if f(r)], rule["need"]) for k, f in pick.items()}
        gap = t[better]["share"] - t[other]["share"]
        whole = gap >= 0.05 and t[better]["mean"] > t[other]["mean"]
        ok = whole and years_for >= 5
        L += ["", f"The bar (written before the run): the {better} months better on both measures, the share by 5 "
                  f"points or more, over 2016-01 to 2024-01 and in at least 5 of its years. Whole sample: share "
                  f"{t[better]['share']:.0%} against {t[other]['share']:.0%} ({gap * 100:+.0f} points), mean "
                  f"{t[better]['mean']:+.2%} against {t[other]['mean']:+.2%}: {'yes' if whole else 'no'}. Years the "
                  f"{better} months were better on both: {years_for} of {years_counted} with 5 or more signals of each "
                  f"type. **{'PASSES' if ok else 'Fails'}.**", ""]
    OUT.write_text("\n".join(L))
    DATA.write_text(json.dumps(out))
    print("\n".join(L))


if __name__ == "__main__":
    main()
