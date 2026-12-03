"""Fetch Alpaca historical news metadata (timestamps) for the jobs in a request file.

    python exchange/claude-c/optbars/fetch_news.py exchange/claude-c/optbars/n1/request.json exchange/claude-c/optbars/n1/out

Purpose: when each news item was published, to compare with when a price moved (claude-c research, read-only).
Writes only the fields needed for timing -- id, created_at, updated_at, symbols, source, headline, url -- never the
summary or the article body, and asks the API for no content (include_content=false).
Job: {"id": "nw:SYM:<label>", "symbols": [...], "start": ISO, "end": ISO, "asset": "news"}.
Reuses fetch.py's rate-limited client (<= 1 request / 0.6 s). A failed request is ERR with its HTTP status, never
"no news". A job that still has a next page after MAX_PAGES is marked truncated. Stdlib only.
"""
import gzip
import json
import os
import sys
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fetch  # noqa: E402

NEWS = "https://data.alpaca.markets/v1beta1/news"
FIELDS = ("id", "created_at", "updated_at", "symbols", "source", "headline", "url")
MAX_PAGES = 200


def run(job):
    items, pages, token = [], 0, None
    while True:
        params = {"symbols": ",".join(job["symbols"]), "start": job["start"], "end": job["end"], "limit": 50,
                  "sort": "asc", "include_content": "false"}
        if token:
            params["page_token"] = token
        code, body = fetch._get(params, NEWS)
        pages += 1
        if code != 200:
            return {"id": job["id"], "ev": "ERR", "http": code, "error": body.get("error"), "pages": pages}
        items += [{k: n.get(k) for k in FIELDS} for n in body.get("news") or []]
        token = body.get("next_page_token")
        if not token or pages >= MAX_PAGES:
            break
    return {"id": job["id"], "ev": "OK", "pages": pages, "truncated": bool(token), "items": items}


def main(request_path, out_dir):
    jobs = json.load(open(request_path, encoding="utf-8"))["jobs"]
    os.makedirs(out_dir, exist_ok=True)
    started = datetime.now(timezone.utc).isoformat(timespec="seconds")
    counts = {"jobs": len(jobs), "OK": 0, "ERR": 0, "truncated": 0, "items": 0, "pages": 0}
    seen = set()
    with gzip.open(os.path.join(out_dir, "news.jsonl.gz"), "wt", encoding="utf-8") as out, \
            open(os.path.join(out_dir, "errors.jsonl"), "w", encoding="utf-8") as errf:
        for i, job in enumerate(jobs):
            row = run(job)
            counts[row["ev"]] += 1
            counts["pages"] += row.get("pages", 0)
            if row["ev"] == "ERR":
                errf.write(json.dumps({k: row.get(k) for k in ("id", "http", "error", "pages")}) + "\n")
                continue
            counts["truncated"] += bool(row["truncated"])
            for it in row["items"]:
                if it["id"] in seen:
                    continue
                seen.add(it["id"])
                counts["items"] += 1
                out.write(json.dumps(dict(it, job=job["id"])) + "\n")
            if i % 50 == 0:
                print(i, job["id"], json.dumps(counts), flush=True)
    counts.update({"started": started, "finished": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    json.dump(counts, open(os.path.join(out_dir, "summary.json"), "w", encoding="utf-8"), indent=1)
    print(json.dumps(counts))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
