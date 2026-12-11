"""Base rates for the evening forecast: what SPY's next session did after evenings like this one, by opening gap.

Context for journal/forecasts/<date>.json, never a rule (CLAUDE.md, Forecasts): each line goes into the reasons with
its sample, and the day's direction stays near 0.50 unless the evidence is one-sided. The numbers were worked out with
throwaway scripts from 2026-11-26 to 2026-12-10; this is the same arithmetic kept in one place.

    python -m zoh.research.dayrates            # tonight's groups, next session by gap bucket
    python -m zoh.research.dayrates --week     # five sessions ahead for a few draws of "evenings like this one"
"""
import argparse
import math
from datetime import date, datetime, timedelta, timezone

BUCKETS = [(-9.0, -1.0), (-1.0, -0.3), (-0.3, 0.3), (0.3, 1.0), (1.0, 9.0)]   # opening gap, percent (forecast if_gap)
VOLATILE = 0.22      # 20-day realized volatility, annualized
BIG_DOWN = -2.0      # open to close, percent (the on-file base rate, SUNDAY_TESTS 80)
RUN_IN = 220         # sessions needed before the first reading (200-day average, 20-day volatility)


def realized_vol(closes, i):
    """Annualized volatility of the 20 daily log returns ending at index i."""
    r = [math.log(closes[j] / closes[j - 1]) for j in range(i - 19, i + 1)]
    m = sum(r) / 20
    return math.sqrt(sum((x - m) ** 2 for x in r) / 19) * math.sqrt(252)


def evenings(days, opens, closes):
    """One record per evening that has a next session: the evening's state and what the next session did."""
    out = []
    for i in range(RUN_IN, len(days) - 1):
        out.append({
            "day": days[i], "next": days[i + 1],
            "vol": realized_vol(closes, i),
            "oc": (closes[i] / opens[i] - 1) * 100,
            "month": (closes[i] / closes[i - 21] - 1) * 100,
            "weekday": date.fromisoformat(days[i + 1]).weekday(),
            "gap": (opens[i + 1] / closes[i] - 1) * 100,
            "next_oc": (closes[i + 1] / opens[i + 1] - 1) * 100,
            "above_prev": closes[i + 1] > closes[i],
        })
    return out


def tally(recs):
    """Share closing above the open, share moving under 1% open to close, share closing above the prior close."""
    n = len(recs)
    if not n:
        return None
    pct = lambda k: round(100 * k / n)
    return {"n": n, "up": pct(sum(r["next_oc"] > 0 for r in recs)),
            "quiet": pct(sum(abs(r["next_oc"]) < 1 for r in recs)), "above_prev": pct(sum(r["above_prev"] for r in recs))}


def by_gap(recs):
    """The tally for each gap bucket (lower bound included, upper excluded), None where the bucket is empty."""
    return [(lo, hi, tally([r for r in recs if lo <= r["gap"] < hi])) for lo, hi in BUCKETS]


def groups(recs, weekday):
    """The draws used in the evening forecast; `weekday` is the next session's (0 = Monday)."""
    volatile = [r for r in recs if r["vol"] >= VOLATILE]
    return {
        "volatile (20-day vol >= 22%)": volatile,
        "volatile, same weekday": [r for r in volatile if r["weekday"] == weekday],
        "after open-to-close <= -2% in a falling month": [r for r in recs if r["oc"] <= BIG_DOWN and r["month"] < 0],
        "every day, same weekday": [r for r in recs if r["weekday"] == weekday],
    }


def week_ahead(days, opens, closes, pick):
    """Five-session returns (percent) after the evenings `pick(i)` accepts."""
    return sorted((closes[i + 5] / closes[i] - 1) * 100 for i in range(RUN_IN, len(days) - 5) if pick(i))


def load(symbol="SPY", start=datetime(2015, 1, 1, tzinfo=timezone.utc)):
    from ..alpaca import Alpaca
    end = datetime.now(timezone.utc) - timedelta(minutes=16)      # the data plan refuses the last 15 minutes
    bars = Alpaca().daily_bars_multi([symbol], start, end)[symbol]
    return [b["t"][:10] for b in bars], [b["o"] for b in bars], [b["c"] for b in bars]


def next_session_weekday(day):
    d = date.fromisoformat(day) + timedelta(days=1)
    while d.weekday() > 4:
        d += timedelta(days=1)
    return d.weekday()        # holidays are not known here: say so when the next session is not the next weekday


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", action="store_true", help="five sessions ahead instead of the next session")
    args = ap.parse_args()
    days, opens, closes = load()
    i = len(days) - 1
    avg200 = sum(closes[i - 199:i + 1]) / 200
    print("through %s: 20-day vol %.0f%%, open to close %+.2f%%, one month %+.1f%%, %+.1f%% from the 200-day average"
          % (days[i], realized_vol(closes, i) * 100, (closes[i] / opens[i] - 1) * 100,
             (closes[i] / closes[i - 21] - 1) * 100, (closes[i] / avg200 - 1) * 100))
    if args.week:
        ma = lambda k: sum(closes[k - 199:k + 1]) / 200
        draws = {
            "volatile": lambda k: realized_vol(closes, k) >= VOLATILE,
            "volatile, within 3% of the 200-day": lambda k: realized_vol(closes, k) >= VOLATILE and abs(closes[k] / ma(k) - 1) <= 0.03,
            "volatile, month <= -4%": lambda k: realized_vol(closes, k) >= VOLATILE and closes[k] / closes[k - 21] - 1 <= -0.04,
            "under the 200-day by less than 2%": lambda k: -0.02 <= closes[k] / ma(k) - 1 < 0,
        }
        for name, pick in draws.items():
            s = week_ahead(days, opens, closes, pick)
            if s:
                q = lambda p: s[int(p * (len(s) - 1))]
                print("%-36s n=%d  up %d%%  p10 %+.1f%%  median %+.1f%%  p90 %+.1f%%"
                      % (name, len(s), round(100 * sum(x > 0 for x in s) / len(s)), q(.1), q(.5), q(.9)))
        return
    recs = evenings(days, opens, closes)
    for name, rs in groups(recs, next_session_weekday(days[i])).items():
        t = tally(rs)
        if not t:
            continue
        print("%s: %d days, up %d%%, under 1%% %d%%, above the prior close %d%%" % (name, t["n"], t["up"], t["quiet"], t["above_prev"]))
        for lo, hi, b in by_gap(rs):
            if b:
                print("   gap %+.1f..%+.1f: up %d%%  under 1%% %d%%  above prior close %d%%  (%d)" % (lo, hi, b["up"], b["quiet"], b["above_prev"], b["n"]))


if __name__ == "__main__":
    main()
