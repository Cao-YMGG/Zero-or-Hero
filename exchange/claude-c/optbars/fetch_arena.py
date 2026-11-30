"""Fetch the arena grid (request-arena.json) and write compact gzipped CSV per underlying plus a summary.

    python exchange/claude-c/optbars/fetch_arena.py exchange/claude-c/optbars/request-arena.json exchange/claude-c/optbars/out-arena

Rows: symbol,t,o,h,l,c,v,n,vw (Alpaca daily option bars). Reuses fetch.py's rate-limited client (<= 1 request / 0.6 s).
A failed job is listed in errors.jsonl with its HTTP status -- an error is never recorded as "no bars". Stdlib only.
"""
import gzip
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch  # noqa: E402


def main(request_path, out_dir):
    jobs = json.load(open(request_path, encoding="utf-8"))["jobs"]
    os.makedirs(out_dir, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    files, counts = {}, {"jobs": len(jobs), "OK": 0, "ERR": 0, "truncated": 0, "symbolsWithBars": 0, "bars": 0}
    errf = open(os.path.join(out_dir, "errors.jsonl"), "w", encoding="utf-8")
    try:
        for i, job in enumerate(jobs):
            row = fetch.run(job)
            counts[row["ev"]] += 1
            if row["ev"] == "ERR":
                errf.write(json.dumps({k: row.get(k) for k in ("id", "http", "error", "pages")}) + "\n")
                continue
            counts["truncated"] += bool(row.get("truncated"))
            under = job["id"].split(":")[1]
            fh = files.get(under)
            if fh is None:
                fh = files[under] = gzip.open(os.path.join(out_dir, "%s.csv.gz" % under), "wt", encoding="utf-8")
                fh.write("symbol,t,o,h,l,c,v,n,vw\n")
            for sym, bs in row["bars"].items():
                counts["symbolsWithBars"] += 1
                for b in bs:
                    counts["bars"] += 1
                    fh.write("%s,%s,%s,%s,%s,%s,%s,%s,%s\n" % (sym, b.get("t"), b.get("o"), b.get("h"), b.get("l"),
                                                              b.get("c"), b.get("v"), b.get("n"), b.get("vw")))
            if i % 200 == 0:
                print(i, job["id"], json.dumps(counts), flush=True)
    finally:
        for fh in files.values():
            fh.close()
        errf.close()
    counts.update({"started": started, "finished": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    json.dump(counts, open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8"), indent=1)
    print(json.dumps(counts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
