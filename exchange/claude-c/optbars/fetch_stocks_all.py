"""Daily bars for every US-listed equity on Alpaca (active AND inactive, so names delisted during the window stay in).

    python exchange/claude-c/optbars/fetch_stocks_all.py exchange/claude-c/optbars/stocks-all.json exchange/claude-c/optbars/out-stocks

Config: {"start": "...", "end": "...", "exchanges": [...], "adjustments": ["raw", "all"]}.
Writes assets.csv (symbol,name,exchange,status,tradable,class) and bars_<adjustment>_<A-Z>.csv.gz
(symbol,t,o,h,l,c,v,n,vw). Market data only. Rate <= 1 request / 0.6 s via fetch.py's client. Stdlib only.
"""
import csv
import gzip
import json
import os
import sys
import urllib.parse
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch  # noqa: E402

STOCK = "https://data.alpaca.markets/v2/stocks/bars"
ASSETS = ["https://paper-api.alpaca.markets/v2/assets", "https://api.alpaca.markets/v2/assets"]


def assets(exchanges):
    out = {}
    for status in ("active", "inactive"):
        rows = None
        for base in ASSETS:
            code, body = fetch._get({"status": status, "asset_class": "us_equity"}, base)
            if code == 200:
                rows = body if isinstance(body, list) else body.get("assets", [])
                break
        if rows is None:
            raise SystemExit("asset list failed for %s" % status)
        for a in rows:
            if a.get("exchange") in exchanges and a.get("symbol") and "." not in a["symbol"]:
                out.setdefault(a["symbol"], a)
    return out


def main(cfg_path, out_dir):
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    os.makedirs(out_dir, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    al = assets(set(cfg["exchanges"]))
    with open(os.path.join(out_dir, "assets.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["symbol", "name", "exchange", "status", "tradable", "class"])
        for s, a in sorted(al.items()):
            w.writerow([s, a.get("name"), a.get("exchange"), a.get("status"), a.get("tradable"), a.get("class")])
    syms = sorted(al)
    counts = {"assets": len(syms), "requests": 0, "errors": 0, "symbolsWithBars": {}, "bars": {}}
    errf = open(os.path.join(out_dir, "errors.jsonl"), "w", encoding="utf-8")
    for adj in cfg["adjustments"]:
        files, seen, nbars = {}, set(), 0
        for i in range(0, len(syms), 100):
            chunk, token, pages = syms[i:i + 100], None, 0
            while True:
                params = {"symbols": ",".join(chunk), "timeframe": "1Day", "start": cfg["start"], "end": cfg["end"],
                          "limit": 10000, "adjustment": adj, "feed": "sip", "sort": "asc"}
                if token:
                    params["page_token"] = token
                code, body = fetch._get(params, STOCK)
                counts["requests"] += 1
                pages += 1
                if code != 200:
                    counts["errors"] += 1
                    err = str(body.get("error"))
                    bad = err.split("invalid symbol:", 1)[1].split('"')[0].split("\\")[0].strip() if "invalid symbol:" in err else None
                    # 2026-11-30 run 46502453689: one invalid name (e.g. "AET_DELISTED") failed its whole batch of 100,
                    # 138 batches, AAPL/AMZN/NVDA among the lost. Drop the named symbol and redo the batch from page 1.
                    if code == 400 and pages == 1 and bad and bad in chunk:
                        chunk = [s for s in chunk if s != bad]
                        errf.write(json.dumps({"adj": adj, "dropped": bad, "http": code}) + "\n")
                        token, pages = None, 0
                        if chunk:
                            continue
                        break
                    errf.write(json.dumps({"adj": adj, "first": chunk[0], "http": code, "error": body.get("error")}) + "\n")
                    break
                for sym, bs in (body.get("bars") or {}).items():
                    seen.add(sym)
                    k = sym[0].upper() if sym[0].isalpha() else "0"
                    fh = files.get(k)
                    if fh is None:
                        fh = files[k] = gzip.open(os.path.join(out_dir, "bars_%s_%s.csv.gz" % (adj, k)), "wt", encoding="utf-8")
                        fh.write("symbol,t,o,h,l,c,v,n,vw\n")
                    for b in bs:
                        nbars += 1
                        fh.write("%s,%s,%s,%s,%s,%s,%s,%s,%s\n" % (sym, b.get("t"), b.get("o"), b.get("h"), b.get("l"),
                                                                  b.get("c"), b.get("v"), b.get("n"), b.get("vw")))
                token = body.get("next_page_token")
                if not token or pages >= 200:
                    break
            if (i // 100) % 20 == 0:
                print(adj, i, len(seen), nbars, flush=True)
        for fh in files.values():
            fh.close()
        counts["symbolsWithBars"][adj] = len(seen)
        counts["bars"][adj] = nbars
    errf.close()
    counts.update({"started": started, "finished": datetime.now(timezone.utc).isoformat(timespec="seconds"), **cfg})
    json.dump(counts, open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8"), indent=1)
    print(json.dumps(counts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
