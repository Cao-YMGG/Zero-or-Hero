# claude-c: Alpaca option bars (branch `c/optbars` only)

The owner allowed claude-c (2026-11-18) to share this repo's Alpaca paper key for **market data only**.
Nothing here places orders or reads the account. The only call to the trading host is the read-only
`GET /v2/options/contracts` (contract list, used by `straddles.py`). Nothing here runs on `main` or `claude/**`.

- `request.json` -- jobs: OCC option symbols, timeframe, start/end (UTC). Built by claude-c from its own ledgers.
- `fetch.py` -- stdlib fetcher for `GET data.alpaca.markets/v1beta1/options/bars`; <= 100 requests/min so this
  repo's own research jobs keep headroom on the shared key; every failed request is logged as ERR, never as "no bars".
- `out/bars.jsonl`, `out/summary.json` -- raw bars and the run summary, committed by the workflow
  `.github/workflows/c-optbars.yml` to this branch.

Stage 1 (this push) is a probe: bars for 16 recorded straddles (12 earnings, Oct-Nov 2026) are compared with
the mids claude-c recorded. Only if they agree (criterion frozen before the fetch) is a larger pull made.

Stage 1 result: PASS -- 16/16 rows had both legs; median |Alpaca - recorded mid| = 0.26%, max 2.1%.
Stage 2: `straddles.py` + `request-v2c.json` -> `out-v2c/` -- ATM straddle (earliest expiry within 14 days after the
reaction session, strike nearest the raw close) from each leg's last 1-minute bar in 15:30-16:00 ET on the last
pre-earnings close, for 4,455 earnings events since 2024-02.
Stage 3: `replay/fetch.py` + `replay/request.json` -> `replay/out/` -- raw data for a replay of two rule-based
paper books (buy a call debit spread after a two-sigma down day, a put debit spread after a two-sigma up day; SPY,
QQQ and seven large caps, signal days since 2024-02): the first 5-minute tick across the line on raw 1-minute stock
bars, the monthly contracts nearest 90 days, each leg's entry price within 30 minutes and its daily closes to the
time exit. Same read-only calls and the same 100-requests/minute ceiling as stages 1-2. Outcomes are scored elsewhere.
Stage 5: `hs1/request.json` -> workflow `c-optbars-hs1.yml` -> artifact `hs1-option-bars` (fetched by `fetch_arena.py`):
daily bars of the monthly calls nearest 90 and 150 days at 0/5/10/15/20/30% above the Monday close plus one strike
2.5% higher, for AAPL MSFT GOOGL AMZN META NVDA TSLA AVGO AMD, Mondays since 2024-02; and raw daily stock bars for
AVGO and AMD since 2016. Same read-only calls and the same 100-requests/minute ceiling.
Stage 6: `min1/request.json` -> workflow `c-optbars-min1.yml` -> artifact `min1-stock-bars`: raw 1-minute stock bars (SIP,
extended hours included) for 20 liquid US names (SPY QQQ IWM, the seven largest tech names, MU AVGO NFLX MSTR AMD HOOD
PLTR ORCL SMCI TSM), 2026-07-01..2026-12-01. Same read-only calls and the same 100-requests/minute ceiling.
Stage 6b: the same workflow re-run for SMH alone (same window).
Stage 7: `z0/request.json` -> workflow `c-optbars-z0.yml` -> artifact `z0-option-bars`: pilot for a same-day-expiry study --
1-minute bars of SPY options expiring 2025-06-11 (calls and puts, strikes 588-618) for that session, SPY 1-minute stock
bars for the same session, and a status-only probe (`z0/probe_quotes.py`) of the historical option quotes and trades
routes for two contracts over five minutes. Same read-only calls and the same 100-requests/minute ceiling.
Stage 8: `z1/request.json` -> workflow `c-optbars-z1.yml` -> artifact `z1-bars` (7-day retention): a same-day-expiry
vertical-spread study on SPY and QQQ since 2024-02. First raw 1-minute stock bars for both, then 1-minute bars of the few
same-day-expiry contracts nearest the price at 09:31, 09:45 and 10:00 each session. Same read-only calls and the same
100-requests/minute ceiling.
Stage 9: the same study on AAPL, MSFT, GOOGL, AMZN, NVDA, META and TSLA, through the same `z1` job file and workflow:
raw 1-minute stock bars first, then 1-minute bars of the same-day-expiry contracts within about 1.5% of the price at the
three morning times. Same read-only calls and the same 100-requests/minute ceiling.
Stage 10: a weekly-expiry study on SPY, QQQ and the same seven names, through the same `z1` job file and workflow:
daily (1Day) bars of the calls expiring the Friday of the following week, strikes within about 1.5% of each entry
day's close, from the entry day to expiry. A three-expiry pilot first, then the full set. Same read-only calls and the
same 100-requests/minute ceiling.
Stage 11: news timestamps (slot `n1`, workflow c-optbars-n1.yml, fetch_news.py): Alpaca historical news metadata -- id, time, symbols, source, headline, url; never the summary or the body (include_content=false). To compare when an item was published with when the price moved. Items go to a workflow artifact kept 1 day; only summary.json and errors.jsonl are committed. Same read-only calls and 100-requests/minute ceiling. A one-month pilot first.
