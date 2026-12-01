"""Blind test of the morning judgment (owner, 2026-11-30: "build a black-box test environment"; part 2).

A past trading day becomes a packet holding only what could be known at 08:30 ET: the last 20 sessions of daily
closes (SPY, QQQ and IWM with open/high/low too), the 08:30 pre-market price against the previous close, the headlines
from the previous 16:00 to 08:30 for the mega caps and the index, the scheduled releases of the day, and the weekday.
The date is not in it: sessions are numbered -20 to -1, month names and years are masked in headlines, and the
packet's id is a hash. The answer key (date, open, close) is written separately and is never shown to the forecaster.

Days are drawn from 2026-07-01 to 2026-09-30: after the model's training data ends, so a forecaster cannot know how
they went, and before the first day CLAUDE.md records an outcome for. A batch holds at most three days, 21 sessions or
more apart, so no packet's history shows another packet's answer.

The forecaster (a fresh session or subagent with no memory and no tools) answers per packet: p_up (SPY closes above its
open), p_quiet (|open-to-close| under 1%), p_above_prev (closes above the previous close). The scorer sets its Brier
scores against always 0.50 and a mechanical baseline that reads only the pre-market gap (the 2004-2026 gap-bucket
table used by the evening forecasts), and against our own live morning p_up on the days that have one.

    python -m zoh.blind make --n 30 --out DIR [--seed 7]     # packets, prompt.md, key.json (needs Alpaca keys)
    python -m zoh.blind score DIR answers.json               # writes DIR/score.md
    python -m zoh.blind vol                                  # tonight's volatility arithmetic (the size baseline)
"""
import argparse
import hashlib
import json
import random
import re
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

from . import journal
from .strategy import ET

ETFS = ["SPY", "QQQ", "IWM", "SMH", "IGV", "XLF", "XLE", "XLV", "XLP", "XLY", "TLT", "USO", "UUP", "GLD", "VIXY"]
STOCKS = ["NVDA", "AAPL", "MSFT", "AMZN", "META", "GOOGL", "TSLA", "AVGO", "MU", "JPM", "WMT", "LLY"]
NEWS = STOCKS + ["SPY", "QQQ"]
FIRST = date(2026, 7, 1)
# CLAUDE.md, which every forecaster in this repository reads, records outcomes of days from 2026-10-07 on; the first
# run (2026-11-30) drew November days and a forecaster recognised 11-20 from it. Days stop before October.
LAST = date(2026, 9, 30)
SPACING = 21      # sessions between two days in one batch: a packet's 20-session history must not hold another's day
PER_BATCH = 3
MONTHS = ("January|February|March|April|May|June|July|August|September|October|November|December|"
          "Jan\\.?|Feb\\.?|Mar\\.?|Apr\\.?|Jun\\.?|Jul\\.?|Aug\\.?|Sept?\\.?|Oct\\.?|Nov\\.?|Dec\\.?")
DATE_RE = re.compile(rf"\b(?:{MONTHS})\s*\d{{0,2}}(?:st|nd|rd|th)?,?\s*(?:20\d\d)?\b|\b20\d\d\b|\b\d{{1,2}}/\d{{1,2}}(?:/\d{{2,4}})?\b")

# The gap-bucket table of the evening forecasts (SPY 2004-2026, 20-day volatility of 22% or more; the buckets are
# the pre-market gap in percent). A forecaster that does not beat this has added nothing to the gap.
BUCKETS = [(-99, -1.0), (-1.0, -0.3), (-0.3, 0.3), (0.3, 1.0), (1.0, 99)]
BASE = {"p_up": [0.47, 0.50, 0.52, 0.53, 0.57], "p_quiet": [0.35, 0.56, 0.66, 0.58, 0.45],
        "p_above_prev": [0.18, 0.32, 0.50, 0.69, 0.88]}


def vol_model(packet, gap):
    """A second mechanical baseline that reads only the packet's numbers: SPY's open-to-close moves of the last 20
    sessions give a spread (sd, percent); the day's open-to-close move is taken as normal around zero with that sd.
    p_quiet = P(|move| < 1%), p_above_prev = P(move > -gap), p_up = 0.50. A forecaster that does not beat it has only
    done this arithmetic (first clean run, 2026-11-30: 28 of 30 summer days were quiet)."""
    import math
    rows = [r for r in (packet.get("daily") or {}).get("SPY") or [] if r]
    moves = [(r[3] / r[0] - 1) * 100 for r in rows if r[0]]
    if len(moves) < 5:
        return {"p_up": 0.5, "p_quiet": 0.5, "p_above_prev": 0.5}
    sd = max(0.2, (sum(m * m for m in moves) / len(moves)) ** 0.5)
    cdf = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
    return {"p_up": 0.5, "p_quiet": round(2 * cdf(1 / sd) - 1, 3), "p_above_prev": round(cdf((gap or 0) / sd), 3)}


def mask(text):
    return DATE_RE.sub("[date]", text)


def bucket(gap):
    return next(i for i, (lo, hi) in enumerate(BUCKETS) if lo <= gap < hi)


def baseline(gap):
    i = bucket(gap)
    return {k: v[i] for k, v in BASE.items()}


def pid(seed, day):
    return hashlib.sha1(f"{seed}:{day}".encode()).hexdigest()[:8]


def _utc(day, hh, mm):
    return datetime.combine(day, time(hh, mm), ET).astimezone(timezone.utc)


def batches(days, all_days, spacing=SPACING, per=PER_BATCH):
    """Group days so that no two in one batch are fewer than `spacing` sessions apart (the first run put a day and
    the day after it in one file, and the later packet's history showed the earlier one's outcome)."""
    pos = {d: all_days.index(d) for d in days}
    out = []
    for d in sorted(days):
        for b in out:
            if len(b) < per and all(abs(pos[d] - pos[x]) >= spacing for x in b):
                b.append(d)
                break
        else:
            out.append([d])
    return out


def make(api, n, out, seed=7, first=FIRST, last=LAST):
    from .alpaca import DATA_URL
    out = Path(out)
    (out / "packets").mkdir(parents=True, exist_ok=True)
    syms = ETFS + STOCKS
    start = datetime.combine(first - timedelta(days=45), time(), ET)
    end = datetime.combine(last + timedelta(days=1), time(), ET)
    # Raw daily bars throughout: the 08:30 prints are raw, and dividend-adjusted closes put a staples or bond fund's
    # pre-market about 1% higher than it was (first batch, 2026-11-30).
    adj = {}
    params = {"symbols": ",".join(syms), "timeframe": "1Day", "start": start.isoformat(), "end": end.isoformat(),
              "feed": "sip", "limit": 10000, "adjustment": "raw"}
    while True:
        page = api._request("GET", f"{DATA_URL}/v2/stocks/bars", params) or {}
        for s_, bars in (page.get("bars") or {}).items():
            adj.setdefault(s_, []).extend(bars)
        if not page.get("next_page_token"):
            break
        params["page_token"] = page["next_page_token"]
    raw = {b["t"][:10]: b for b in adj["SPY"]}
    spy_days = sorted(raw)
    days = [d for d in spy_days if first.isoformat() <= d <= last.isoformat()]
    rng = random.Random(seed)
    chosen = sorted(rng.sample(days, min(n, len(days))))
    events = journal.load_events()
    closes = {s: {b["t"][:10]: b for b in bars} for s, bars in adj.items()}
    key, packets = {}, []
    for d in chosen:
        day = date.fromisoformat(d)
        i = spy_days.index(d)
        prior = spy_days[max(0, i - 20):i]
        prev = spy_days[i - 1]
        hist = {}
        for s in syms:
            rows = [closes.get(s, {}).get(x) for x in prior]
            if s in ("SPY", "QQQ", "IWM"):
                hist[s] = [None if r is None else [r["o"], r["h"], r["l"], r["c"]] for r in rows]
            elif s in ETFS:
                hist[s] = [None if r is None else r["c"] for r in rows[-10:]]
            else:
                hist[s] = [None if r is None else r["c"] for r in rows[-5:]]
        params = {"symbols": ",".join(syms), "timeframe": "5Min", "start": _utc(day, 7, 0).isoformat(),
                  "end": _utc(day, 8, 31).isoformat(), "feed": "sip", "limit": 10000}
        pre = {}
        while True:
            page = api._request("GET", f"{DATA_URL}/v2/stocks/bars", params) or {}
            for s, bars in (page.get("bars") or {}).items():
                pre.setdefault(s, []).extend(bars)
            if not page.get("next_page_token"):
                break
            params["page_token"] = page["next_page_token"]
        premarket = {}
        for s in syms:
            pc = raw[prev]["c"] if s == "SPY" else (closes.get(s, {}).get(prev) or {}).get("c")
            bars = [b for b in pre.get(s, []) if b["t"] <= _utc(day, 8, 30).strftime("%Y-%m-%dT%H:%M:%SZ")]
            if pc and bars:
                premarket[s] = round((bars[-1]["c"] / pc - 1) * 100, 2)
        heads = []
        try:
            items = api.news(NEWS, _utc(date.fromisoformat(prev), 16, 0), _utc(day, 8, 30), limit=50)
        except Exception:  # noqa: BLE001 - a packet without headlines is still a packet
            items = []
        for it in sorted(items, key=lambda x: x["created_at"]):
            t = datetime.fromisoformat(it["created_at"].replace("Z", "+00:00")).astimezone(ET)
            when = ("previous evening " if t.date() < day else "") + t.strftime("%H:%M")
            heads.append(f"{when} [{','.join(it.get('symbols', [])[:4])}] {mask(it['headline'])}")
        p = pid(seed, d)
        packet = {"id": p, "weekday": day.strftime("%A"), "scheduled_today": events.get(d, []),
                  "previous_close": {"SPY": raw[prev]["c"]},
                  "sessions": "SPY, QQQ, IWM: sessions -20 to -1; other funds the last 10; single stocks the last 5",
                  "daily": hist, "premarket_0830_pct_vs_previous_close": premarket, "headlines": [h[:130] for h in heads[-20:]]}
        (out / "packets" / f"{p}.json").write_text(json.dumps(packet, indent=1) + "\n")
        packets.append(packet)
        key[p] = {"date": d, "prev_close": raw[prev]["c"], "open": raw[d]["o"], "close": raw[d]["c"],
                  "gap_0830": premarket.get("SPY")}
    (out / "key.json").write_text(json.dumps(key, indent=1) + "\n")
    # One file per batch of at most three packets spaced 21 sessions apart; a reader's single file read is cut off
    # near 25,000 tokens (the first run's ten-packet files ran past it).
    by_day = {key[p["id"]]["date"]: p for p in packets}
    groups = batches(list(by_day), spy_days)
    for j, g in enumerate(groups, 1):
        chunk = [by_day[d] for d in g]
        rng.shuffle(chunk)        # the order in the prompt must not hint at the calendar
        (out / f"prompt_{j}.md").write_text(prompt(chunk))
    (out / "batches.json").write_text(json.dumps([[by_day[d]["id"] for d in g] for g in groups]) + "\n")
    return out


INSTRUCTIONS = """You are making the pre-market call for US trading days, one packet per day. The dates are hidden on
purpose and the days are after your training data ends: you cannot know how they went, so do not guess a date.
Use only the packets below. Do not use any tool, file, repository or web search. The days in this file are at
least a month apart: no packet shows how another packet's day went.

Each packet has: the weekday; scheduled releases (CPI, FOMC, NFP...); SPY's previous close; the last 20 sessions of
daily bars (SPY, QQQ, IWM: 20 sessions as [open, high, low, close]; the other funds' last 10 closes; the single
stocks' last 5 closes; the last entry is the previous session); the 08:30 ET pre-market price of each symbol in percent against its previous close; and the headlines from
the previous 16:00 to 08:30 ET on the mega caps and the index (dates masked as [date]).

For every packet give three honest probabilities and one short reason:
  p_up          SPY closes above its OPEN today (open to close; the overnight gap is already in the open)
  p_quiet       SPY's open-to-close move is smaller than 1% either way
  p_above_prev  SPY closes above the PREVIOUS close shown in the packet
0.50 means you do not know; say so rather than lean. Do not leave 0.40-0.60 for direction unless the evidence is
one-sided. Over 20 years the open-to-close direction is close to a coin flip on most days.

Answer with one JSON array and nothing else after it:
[{"id": "...", "p_up": 0.00, "p_quiet": 0.00, "p_above_prev": 0.00, "why": "..."}, ...]
"""


def prompt(packets):
    return INSTRUCTIONS + "\n\nPACKETS\n" + "\n".join(json.dumps(p, separators=(",", ":")) for p in packets) + "\n"


def outcomes(k):
    move = k["close"] / k["open"] - 1
    return {"p_up": int(k["close"] > k["open"]), "p_quiet": int(abs(move) < 0.01),
            "p_above_prev": int(k["close"] > k["prev_close"])}


def live_p_up(day):
    p = journal.bias_path(date.fromisoformat(day))
    if not p.exists():
        return None
    v = json.loads(p.read_text()).get("p_up")
    return v if isinstance(v, (int, float)) else None


def score(out, answers):
    out = Path(out)
    key = json.loads((out / "key.json").read_text())
    ans = {a["id"]: a for a in answers if a.get("id") in key}
    rows = []
    for p, k in key.items():
        if p not in ans:
            continue
        o = outcomes(k)
        base = baseline(k["gap_0830"] if k.get("gap_0830") is not None else 0.0)
        pk = out / "packets" / f"{p}.json"
        vol = vol_model(json.loads(pk.read_text()), k.get("gap_0830")) if pk.exists() else None
        rows.append({"id": p, "date": k["date"], "gap": k.get("gap_0830"), "o": o, "a": ans[p], "base": base, "vol": vol,
                     "live": live_p_up(k["date"]), "move": round((k["close"] / k["open"] - 1) * 100, 2)})
    lines = [f"# Blind test of the morning judgment ({len(rows)} days answered of {len(key)})", "",
             "Brier score per claim (lower is better; always 0.50 scores 0.250). Baseline: the gap-bucket table alone.",
             "Volatility model: SPY's last 20 open-to-close moves as a normal spread (arithmetic on the packet only).",
             "", "| claim | forecaster | gap baseline | volatility model | always 0.50 | days |",
             "|---|---|---|---|---|---|"]
    res = {}
    for c in ("p_up", "p_quiet", "p_above_prev"):
        f = [(float(r["a"][c]) - r["o"][c]) ** 2 for r in rows if isinstance(r["a"].get(c), (int, float))]
        b = [(r["base"][c] - r["o"][c]) ** 2 for r in rows]
        h = [(0.5 - r["o"][c]) ** 2 for r in rows]
        v = [(r["vol"][c] - r["o"][c]) ** 2 for r in rows if r.get("vol")]
        res[c] = {"forecaster": sum(f) / len(f) if f else None, "baseline": sum(b) / len(b) if b else None,
                  "vol_model": sum(v) / len(v) if v else None, "n": len(f)}
        vm = f"{res[c]['vol_model']:.3f}" if v else "-"
        lines.append(f"| {c} | {res[c]['forecaster']:.3f} | {res[c]['baseline']:.3f} | {vm} | {sum(h) / len(h):.3f} | {len(f)} |"
                     if f else f"| {c} | - | - | - | - | 0 |")
    live = [r for r in rows if r["live"] is not None]
    if live:
        lb = sum((r["live"] - r["o"]["p_up"]) ** 2 for r in live) / len(live)
        fb = sum((float(r["a"]["p_up"]) - r["o"]["p_up"]) ** 2 for r in live) / len(live)
        lines += ["", f"On the {len(live)} days that also have a live morning p_up: live {lb:.3f}, blind {fb:.3f}."]
    ups = [float(r["a"]["p_up"]) for r in rows]
    if ups:
        lines += ["", f"Spread of the blind p_up: {min(ups):.2f} to {max(ups):.2f}; "
                  f"{sum(1 for u in ups if u >= 0.6 or u <= 0.4)} of {len(ups)} outside 0.40-0.60."]
        for lo, hi in ((0, 0.45), (0.45, 0.55), (0.55, 1.01)):
            g = [r for r in rows if lo <= float(r["a"]["p_up"]) < hi]
            if g:
                lines.append(f"- p_up {lo:.2f}-{min(hi, 1):.2f}: {len(g)} days, SPY closed above its open on "
                             f"{sum(r['o']['p_up'] for r in g)}")
    lines += ["", "| id | date | gap | open to close | p_up | p_quiet | p_above_prev | live p_up | why |",
              "|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: r["date"]):
        a = r["a"]
        lines.append(f"| {r['id']} | {r['date']} | {r['gap']} | {r['move']:+.2f}% | {a['p_up']} | {a['p_quiet']} | "
                     f"{a['p_above_prev']} | {r['live'] if r['live'] is not None else ''} | {str(a.get('why', ''))[:120]} |")
    (out / "score.md").write_text("\n".join(lines) + "\n")
    (out / "score.json").write_text(json.dumps({"claims": res, "rows": rows}, indent=1, default=str) + "\n")
    return res, lines


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    m.add_argument("--n", type=int, default=30)
    m.add_argument("--out", required=True)
    m.add_argument("--seed", type=int, default=7)
    sub.add_parser("vol", help="tonight's volatility arithmetic for the evening forecast's size claims")
    s = sub.add_parser("score")
    s.add_argument("out")
    s.add_argument("answers")
    args = ap.parse_args()
    if args.cmd == "vol":
        from .alpaca import Alpaca
        end = datetime.now(ET) - timedelta(minutes=20)
        bars = Alpaca().stock_bars("SPY", end - timedelta(days=40), end, "1Day", feed="sip")[-20:]
        packet = {"daily": {"SPY": [[b["o"], b["h"], b["l"], b["c"]] for b in bars]}}
        through = bars[-1]["t"][:10] if bars else "?"
        for g in (-1.0, -0.5, 0.0, 0.5, 1.0):
            v = vol_model(packet, g)
            print(f"through {through}, gap {g:+.1f}%: p_quiet {v['p_quiet']:.2f}, p_above_prev {v['p_above_prev']:.2f}")
        return
    if args.cmd == "make":
        from .alpaca import Alpaca
        out = make(Alpaca(), args.n, args.out, args.seed)
        files = sorted(out.glob("prompt_*.md"))
        print(f"wrote {out}/packets, {len(files)} prompt files (largest {max(f.stat().st_size for f in files)} chars), key.json")
    else:
        text = Path(args.answers).read_text()
        arr = json.loads(text[text.index("["):text.rindex("]") + 1])
        _, lines = score(args.out, arr)
        print("\n".join(lines[:12]))


if __name__ == "__main__":
    main()
