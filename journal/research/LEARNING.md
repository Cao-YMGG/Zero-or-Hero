# The daily study log

Owner, 2026-12-11: "你也可以去youtube 学习 每天都学习下 比较好" (after the first literature round, LITERATURE.md).

## How it runs
- One source each weekday, after the 12:10 exchange file is pushed; about fifteen minutes. The Sunday review reads the
  week's entries.
- Sources: papers (journal or working paper), talks and videos (YouTube included), exchange and broker research (Cboe,
  CME, tastylive, Option Alpha), books' own data. Taken from the queue below; a question from that day's post-mortem
  or from the owner goes to the front.
- How it was read is written down: `paper` (full text), `abstract`, `transcript` (a video's captions), `written version`
  (the paper, post or slides behind a video), `secondary` (someone's summary). A video whose words could not be read
  is logged as `not read`; nothing is summarised from a title or a thumbnail.
- Each entry: the claim in a line or two; the evidence the source itself gives (sample, years, costs, and what the
  author sells); what our own records say about the same thing; a verdict: `context` (nothing to do),
  `observation`, or `test` (a candidate for SUNDAY_TESTS).
- A source's claim is never executed and never moves a rule. At most one new SUNDAY_TESTS item a week comes from this
  log, chosen at the Sunday review with its bar written before the run; the rest wait in the queue of candidates.
- A video or a post from someone who sells courses, signals or software is read for its testable claim only. A
  result shown without costs, without the losing years or without the number of trades is logged as such.
- YouTube from this machine (checked 2026-12-11): titles and channel feeds load; the captions are refused to this
  cloud address ("IpBlocked" from the standard transcript reader), and the machine's own browser gets Google's
  "I'm not a robot" check instead of the video (not solved, not worked around). A paid connector (VideoDB: $10 of
  free credit, then per minute) was looked at and turned down by the owner. The owner's computer is listed for Remote
  Control but is not offered to cloud sessions. Until one of these changes, a video is studied through its written
  version when one exists, and logged `not read` when none does.

## Candidates for a test (waiting for a Sunday)
- (none yet beyond SUNDAY_TESTS 93 and 94, which came from the 12-11 round)

## Queue
1. Gao, Han, Li, Zhou, "Market intraday momentum" (JFE 2018), full text: thresholds, volatility and volume splits
   (for SUNDAY_TESTS 93).
2. Vilkov, "0DTE Trading Rules", full text or the author's data page: which conditions made a buyer's rule pay, if any.
3. Zarattini, Aziz, "Can Day Trading Really Be Profitable?" (opening range breakout, 2023): the 09:35 entry, against
   ENTRYMINUTE.md (09:35 beat 10:00 on 45 trades only).
4. Option Alpha, "Morning vs. Afternoon 0DTE Backtested Options Strategies" (video; written version if any).
5. tastylive research on profit targets for same-day trades (a 25% target: win rate up, average profit down), against
   EXITS.md.
6. Savor, Wilson on returns on announcement days (JFQA 2013), against our skip of FOMC and CPI days (SUNDAY_TESTS 92).
7. Dim, Eraker, Vilkov, "0DTEs: Trading, Gamma Risk and Volatility Propagation": whether same-day gamma makes moves
   run or stall.
8. Beckmeyer, Branger, Gayda, "Retail Traders Love 0DTE Options", full text: what retail buys and what it pays.
9. Kadan, Michaely, Moulton, "Trading in the Presence of Short-Lived Private Information: Evidence from Analyst
   Recommendation Changes" (JFQA): who trades before an upgrade is public.
10. Position sizing for a buyer of options with a small account (Kelly with a -100% outcome), for SUNDAY_TESTS 90.

## Log

### 2026-12-11 (Fri) — the first round
- **Source**: about fifteen papers on same-day options, intraday momentum, rating changes, expiry week and day traders.
  Six read as `paper`, the rest `abstract` or `secondary`; each is marked in LITERATURE.md.
- **Claims**: buying same-day index options loses on average and more the further out of the money; intraday
  momentum sits in the last half hour and on short-gamma days; one share-based trend rule from 10:00 pays with a
  volatility-scaled entry and a stop; an upgrade is paid at the open; 97% of persistent day traders lose.
- **Our records**: OPENDRIVE.md (-26% a trade on 1,331), R7, R4 and R3 agree. spy_open_drive is outside the half hour
  the momentum papers measure.
- **Verdict**: `test` twice (SUNDAY_TESTS 93 and 94, already on the list). No rule changed.
- **YouTube**: four videos found (WaveLabs on the "noise area" rule; Option Alpha on morning against afternoon
  same-day trades; Option Omega on a same-day trade that stopped working; one on the closing hour). All `not read`:
  captions refused to this machine. The first is a retelling of the Zarattini paper, which was read in full.
