"""Status-only probe: does Alpaca serve HISTORICAL option quotes (bid/ask) or trades for a past session?

    python exchange/claude-c/optbars/z0/probe_quotes.py exchange/claude-c/optbars/z0/request.json exchange/claude-c/optbars/z0/out

Reads request["quoteProbe"] (two OCC symbols, a 5-minute UTC window). For each route it records the HTTP status,
the top-level keys, how many rows came back per symbol and the first row (prices and sizes only). Nothing else.
Same rate-limited client as fetch.py (<= 1 request / 0.6 s). Never prints the key. Stdlib only.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import fetch  # noqa: E402

ROUTES = {"quotes": "https://data.alpaca.markets/v1beta1/options/quotes",
          "trades": "https://data.alpaca.markets/v1beta1/options/trades"}


def main(request_path, out_dir):
    p = json.load(open(request_path, encoding="utf-8"))["quoteProbe"]
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for name, url in ROUTES.items():
        params = {"symbols": ",".join(p["symbols"]), "start": p["start"], "end": p["end"], "limit": 1000, "sort": "asc"}
        code, body = fetch._get(params, url)
        data = body.get(name) if isinstance(body, dict) else None
        rows.append({"route": name, "http": code, "keys": sorted(body) if isinstance(body, dict) else None,
                     "error": body.get("error") if isinstance(body, dict) else None,
                     "rows": {s: len(v) for s, v in (data or {}).items()},
                     "first": {s: v[0] for s, v in (data or {}).items() if v}})
    json.dump(rows, open(os.path.join(out_dir, "quote_probe.json"), "w", encoding="utf-8"), indent=1)
    print(json.dumps([{k: r[k] for k in ("route", "http", "rows")} for r in rows]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
