# The black-box replay of the bot (2026-11-30)

Owner: "能搭个黑盒测试环境吗". `zoh/replay.py` runs the live loop (`zoh/bot.py` main, unchanged) over one market day
against a fake broker, on a simulated clock, with every journal write sent to a temporary folder. Only inputs (market
data, config, the bias files, the journal as it stood that morning) and outputs (broker orders, trades.csv, exits.csv,
ledgers.json, state.json, the log) are looked at. A day takes under two seconds.

## Two kinds of day
- **Synthetic** (`tests/test_replay.py`, no network): price paths drawn by hand, options priced with Black-Scholes.
  Seven scenarios with a known right answer: a quiet day trades nothing; a holiday writes nothing; SPY +0.6% by 10:00
  on a Monday buys one call at 10:01 from spy_open_drive's ledger and the ledger books exactly the broker's fill; a call
  that is worthless at 15:45 is refused a market sale, the penny limit goes unfilled and the trade is booked at 0
  ("expired"); an NVDA gap down confirmed at 10:00 buys one put from nvda_gapdown_put's ledger; the sniper stays in the
  shadow (no broker order, S2) and its Friday contract is carried; the real journal is never touched.
- **Recorded** (`python -m zoh.replay --record <day>` saves SIP minute bars, 70 days of daily bars and the option prints
  of SPY's same-day chain and each stock's nearest expiry to journal/replay/<day>.json.gz; `--run <day>` replays it
  from the journal as it stood that morning and prints live against replay).

## First recorded days
| day | live (trades.csv) | replay |
|---|---|---|
| 11-24 | spy_open_drive real: SPY 724C 1.73 -> 0.01 (time), bought 10:01 | SPY 723C 1.95 -> 0.00 (expired), bought 10:01 |
| 11-30 | stock_open_drive shadow (ledger paused): NVDA 150C 0.98 -> 1.61, no real order | NVDA 150C 0.97 -> 1.53, no real order |

Same variant, same minute, same contract or one strike apart, same outcome. The first 11-24 replay bought the 726C at
1.12: it had started from tonight's ledger ($238) instead of that morning's ($410); `rewind()` now takes the later real
trades back out of ledgers.json and the main anchor before a past day is replayed.

## What the box cannot do (the fill model)
An option's quote is its last minute print plus and minus a half spread (2% of the price for SPY/QQQ/IWM, 5% for single
stocks, at least a cent). The live bot reads Alpaca's indicative quotes, which can carry greeks; the replay computes
delta from its own mid, so the chosen strike can differ by one. Under about $0.05 the model often shows no bid where the
live market had $0.01 (11-24: live sold at 0.01, replay booked 0).

## Found on the way (no change yet)
When the 15:45 market sale of an expiring contract finds no bid and the penny limit goes unfilled, `Bot.close()` books
the real trade at 0 ("expired"), and the end-of-day `sweep()` may then still sell the same contract for $0.01: the
broker is up to $1 a contract ahead of the journal. Seen in the 11-24 replay; it has not happened live (the market sale
filled). Small, and left as it is.

## Use
Before a change to zoh/bot.py, zoh/strategy.py, zoh/ledgers.py or config/strategy.json goes to main:
`python -m unittest tests.test_replay` (the scenarios and the recorded days). A day worth keeping (a real order, an
edge case) is recorded the same evening with `--record` and gets a test.
