"""SUNDAY_TESTS 73: the 3% line and the day's extreme, on real option prices.

Every intraday idea in journal/opportunities.csv (first mention of a stock and direction per day) is bought at its
listing minute: the option nearest 0.20 delta on the nearest expiry (same day when the name has one, else that week's
Friday), out on the trail used by zoh.realopt (after doubling, sell on a 40% giveback, never under cost) or at 15:45.
Costs 10% of the price each way (5% as a bracket), at least $0.01.

Groups by how far the stock had gone the idea's way from its open when listed: past 3% at the day's extreme (within
0.25% of it), past 3% off it, within 3% of the open. Bar, written 2026-11-18: if the past-3%-and-off-the-extreme group
is positive without its best two and no worse than the within-3% group, "past the 3% line" stops counting against an
idea and "at the extreme" (T3) is what stays.

    python -m zoh.research.line3          # writes journal/research/LINE3.md and line3.json
    python -m zoh.research.line3 --from-json   # rebuilds the report from line3.json
"""
import csv
import json
import sys
from datetime import date, datetime, timedelta

from .. import journal
from ..alpaca import Alpaca, AlpacaError
from ..realopt import has_same_day_expiry, pick_and_trade

OUT_MD = journal.JOURNAL_DIR / "research" / "LINE3.md"
OUT_JSON = journal.JOURNAL_DIR / "research" / "line3.json"


def nearest_expiry(sym, day):
    if has_same_day_expiry(sym, day):
        return day
    d = day
    while d.weekday() != 4:
        d += timedelta(days=1)
    return d


def group(r):
    gone = (float(r["entry"]) / float(r["open"]) - 1) * 100 * (1 if r["direction"] == "call" else -1)
    ext = r.get("from_extreme_pct")
    at = ext not in ("", "first", None) and float(ext) < 0.25
    if gone >= 3:
        return "past 3%, at the extreme" if at else "past 3%, off the extreme"
    return "within 3%, at the extreme" if at else "within 3%, off the extreme"


def cut(xs):
    xs = sorted(xs, reverse=True)
    a = lambda v: sum(v) / len(v) * 100 if v else float("nan")
    return {"n": len(xs), "avg": a(xs), "wo1": a(xs[1:]), "wo2": a(xs[2:]), "win": (sum(x > 0 for x in xs) / len(xs)) if xs else 0}


def fmt(c, places=0):
    if not c["n"]:
        return "none"
    return f"{c['avg']:+.{places}f}% / {c['wo1']:+.{places}f}% / {c['wo2']:+.{places}f}% ({c['n']}, {c['win']:.0%} won)"


def main():
    rows = [r for r in csv.DictReader(open(journal.JOURNAL_DIR / "opportunities.csv"))
            if r["source"] == "intraday" and r.get("repeat") in ("0", "") and r.get("final") == "1"
            and r["direction"] in ("call", "put") and r.get("open") and r.get("entry")]
    if "--from-json" in sys.argv:          # rebuild the report from the saved trades, no data requests
        saved = json.loads(OUT_JSON.read_text())
        return report(rows, saved["rows"], saved["skipped"])
    api = Alpaca()
    out, skipped = [], []
    for r in rows:
        day = date.fromisoformat(r["date"])
        t = datetime.strptime(r["time"], "%H:%M").time()
        kind = r["direction"]
        try:
            tr = pick_and_trade(api, r["symbol"], day, t, float(r["entry"]), kind, 0.20,
                                expiry=nearest_expiry(r["symbol"], day))
        except AlpacaError as e:
            tr = None
        if not tr:
            skipped.append(f"{r['date']} {r['symbol']} {kind}")
            continue
        row = {"date": r["date"], "time": r["time"], "symbol": r["symbol"], "direction": kind, "group": group(r),
               "contract": tr["contract"], "delta": tr["delta"], "px": tr["px"], "pnl_10": tr["pnl_10"], "pnl_5": tr["pnl_5"],
               "stock_pct": float(r["entry_close_pct"] or 0) / 100}
        out.append(row)
        print(row["date"], row["symbol"], kind, row["group"], round(row["pnl_10"], 3), file=sys.stderr)
    report(rows, out, skipped)


def report(rows, out, skipped):
    groups = ["past 3%, at the extreme", "past 3%, off the extreme", "within 3%, at the extreme", "within 3%, off the extreme"]
    lines = ["# The 3% line and the day's extreme on real option prices (SUNDAY_TESTS 73)", "",
             f"Intraday ideas {rows[0]['date'] if rows else ''} to {rows[-1]['date'] if rows else ''} (first mention per day), "
             "the option nearest 0.20 delta on the nearest expiry bought at the listing minute, out on a trail after "
             "doubling or at 15:45. Each cell: average / without the best / without the best two (trades, share won).", "",
             "| group | stock, listing to close | option, 10% a side | option, 5% a side |", "|---|---|---|---|"]
    cells = {}
    for g in groups + ["all"]:
        sel = [x for x in out if g == "all" or x["group"] == g]
        cells[g] = {"stock": cut([x["stock_pct"] for x in sel]), "opt10": cut([x["pnl_10"] for x in sel]),
                    "opt5": cut([x["pnl_5"] for x in sel])}
        lines.append(f"| {g} | {fmt(cells[g]['stock'], 2)} | {fmt(cells[g]['opt10'])} | {fmt(cells[g]['opt5'])} |")
    lines += ["", f"Not priced ({len(skipped)}): " + ", ".join(skipped)]
    OUT_JSON.write_text(json.dumps({"rows": out, "cells": cells, "skipped": skipped}, indent=1) + "\n")
    OUT_MD.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
