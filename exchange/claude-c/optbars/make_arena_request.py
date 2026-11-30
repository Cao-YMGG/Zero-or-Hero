"""Build request-arena.json: a plain strike grid of option contracts for 9 underlyings over 2024-12-31..2026-09-30.

Grid (market data only, no positions, no strategy): for every expiry in range, the strikes between 0.88x the lowest
and 1.12x the highest underlying close seen while that expiry is within its window, on a fixed increment.
  - SPY, QQQ: every trading day is an expiry (window 7 calendar days); Fridays also get the 35-day window.
  - all 9: every Friday expiry (window 35 days); third-Friday monthlies get a 75-day window.
Nonexistent strikes simply come back with no bars.

    python make_arena_request.py <closes_dir> <out_json>
closes_dir holds <SYM>.csv with date,close (daily).
"""
import csv
import json
import sys
from datetime import date, timedelta

UNDER = ["SPY", "QQQ", "AAPL", "MSFT", "GOOGL", "AMZN", "META", "NVDA", "TSLA"]
DAILY = {"SPY", "QQQ"}
FIRST, LAST = date(2024, 12, 31), date(2026, 9, 30)
HOLIDAYS = {date(2025, 1, 1), date(2025, 1, 9), date(2025, 1, 20), date(2025, 2, 17), date(2025, 4, 18), date(2025, 5, 26),
            date(2025, 6, 19), date(2025, 7, 4), date(2025, 9, 1), date(2025, 11, 27), date(2025, 12, 25),
            date(2026, 1, 1), date(2026, 1, 19), date(2026, 2, 16), date(2026, 4, 3), date(2026, 5, 25),
            date(2026, 6, 19), date(2026, 7, 3), date(2026, 9, 7), date(2026, 11, 26), date(2026, 12, 25)}


def inc(sym, px):
    if sym in DAILY:
        return 1.0
    if px < 150:
        return 1.0
    if px < 500:
        return 2.5
    return 5.0


def tday(d):
    return d.weekday() < 5 and d not in HOLIDAYS


def prev_tday(d):
    while not tday(d):
        d -= timedelta(days=1)
    return d


def occ(sym, exp, cp, k):
    return "%s%s%s%08d" % (sym, exp.strftime("%y%m%d"), cp, round(k * 1000))


def main(closes_dir, out):
    jobs, nsym = [], 0
    for sym in UNDER:
        px = {}
        for r in csv.DictReader(open("%s/%s.csv" % (closes_dir, sym), encoding="utf-8")):
            px[date.fromisoformat(r["date"][:10])] = float(r["close"])
        days = sorted(d for d in px if FIRST <= d <= LAST)
        exps = {}                                             # expiry -> window in calendar days
        d = FIRST
        while d <= LAST + timedelta(days=80):
            if d.weekday() == 4:
                e = prev_tday(d)
                third = 15 <= d.day <= 21
                exps[e] = max(exps.get(e, 0), 75 if third else 35)
            if sym in DAILY and tday(d):
                exps[d] = max(exps.get(d, 0), 7)
            d += timedelta(days=1)
        for e, w in sorted(exps.items()):
            win = [x for x in days if 0 <= (e - x).days <= w]
            if not win:
                continue
            lo, hi = min(px[x] for x in win) * 0.88, max(px[x] for x in win) * 1.12
            step = inc(sym, (lo + hi) / 2)
            k0 = int(lo // step) * step
            ks = []
            k = k0
            while k <= hi:
                if k >= lo:
                    ks.append(round(k, 2))
                k += step
            syms = [occ(sym, e, cp, k) for k in ks for cp in ("C", "P")]
            nsym += len(syms)
            for i in range(0, len(syms), 100):
                jobs.append({"id": "arena:%s:%s:%d" % (sym, e.isoformat(), i // 100), "timeframe": "1Day",
                             "start": (win[0] - timedelta(days=1)).isoformat() + "T00:00:00Z",
                             "end": (e + timedelta(days=1)).isoformat() + "T00:00:00Z", "symbols": syms[i:i + 100]})
    json.dump({"purpose": "claude-c: plain strike grid of daily option bars, 9 underlyings, 2024-12-31..2026-09-30 (research)",
               "jobs": jobs}, open(out, "w", encoding="utf-8"), separators=(",", ":"))
    print("jobs", len(jobs), "symbols", nsym)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
