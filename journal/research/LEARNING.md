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
- Changed the same night (2026-12-11 01:30 ET, owner: "用这台电脑的浏览器上 YouTube 找相关视频自己学"): from a
  session running in the desktop app on the owner's computer, the app's built-in browser opens YouTube with no robot
  check, and a video's own "Show transcript" panel (expand the description, then the button under Transcript) gives
  the full captions, which are read as page text. The caption file fetched directly comes back empty, so the panel is
  the route. Videos read this way are logged `transcript`. A cloud session still cannot do this.

## Candidates for a test (waiting for a Sunday)
- (SUNDAY_TESTS 93 and 94 came from the 12-11 round and are already on the list.)
- **C1. R7 at a 14:30 entry** (from Option Alpha, 12-11 night). R7 covers 10:00 entries only. Same spread as
  SELLSIDE.md (0.30 delta, 5-point wing, both sides) entered at 14:30 and held to the close, against the 10:00 version,
  with SELLSIDE's cost bracket and rising/falling split. Bar to write before the run. If the later entry is no better
  than R7's 10:00 at a cent a leg, nothing changes.
- **C2. A long SPY iron fly on mornings when volatility opens lower** (from Option Omega, 12-11 night). Buy the
  at-the-money straddle at 09:32 and sell wings 0.5% away, hold to the close, only when VIX's first print after 09:30
  is below its 16:15 close; against the same trade on the other mornings and on every morning. Data question first:
  Alpaca has no VIX index, so the condition needs a source (VIXY or VIX futures are stand-ins, said so if used). The
  author chose the condition after showing the plain trade did not pay, which is the usual way in (CLAUDE.md,
  "a short record that looks good"); the test has to be on SPY's real option prices, by year and month type.

## Queue
1. Gao, Han, Li, Zhou, "Market intraday momentum" (JFE 2018), full text: thresholds, volatility and volume splits
   (for SUNDAY_TESTS 93).
2. Vilkov, "0DTE Trading Rules", full text or the author's data page: which conditions made a buyer's rule pay, if any.
3. Zarattini, Aziz, "Can Day Trading Really Be Profitable?" (opening range breakout, 2023): the 09:35 entry, against
   ENTRYMINUTE.md (09:35 beat 10:00 on 45 trades only).
4. ~~Option Alpha, "Morning vs. Afternoon 0DTE Backtested Options Strategies"~~ read 12-11 night (log below).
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

### 2026-12-11 (Fri, 01:30 ET) — three videos, read as `transcript`
The owner asked for this round from YouTube in the desktop app's own browser. All three come from companies that sell
the backtester shown; none shows a losing year in full, a per-trade table or a test on data the condition was not
found on.

**1. Option Alpha (Kirk), "Morning vs. Afternoon 0DTE Backtested Options Strategies"** (16 min, about 2024;
youtube.com/watch?v=Iy__R2cWrrI). `transcript`.
- **Claim**: an SPX same-day iron condor, short strikes nearest 0.30 delta, $5 wings, one contract, held to expiry
  with no stop or target, FOMC days skipped, 5 cents slippage a side: entered at 10:30 it lost (profit factor 0.98,
  win 48%, average about -$3, max drawdown about $4,600); entered at 14:30 it won (profit factor about 1.20, win "just
  over 50%", about $25 less credit, max drawdown about $2,500, most capital at risk $1,500 against $3,100).
- **Evidence**: about three years of SPX, close to 700 trades a version. No table by year; the dollar gap between the
  two is garbled in the captions and is not quoted here. One time each, no other times shown. He notes that six
  months in (June 2022) the afternoon version was $1,200 down and the morning one ahead.
- **Our records**: R7 (SELLSIDE.md: SPY at 10:00, 0.30 delta, 5-point wing, out at 15:45 or twice the credit) found
  the seller with no edge after a cent a leg; his 10:30 result agrees. We never tested a later entry. His six-months
  remark is CLAUDE.md's point that one quarter against the next says little.
- **Verdict**: `test` (C1 above). Not a reason to sell anything: R7 stands until C1 runs.

**2. Option Omega (Matt), "The 0 DTE Options Trade Nobody Talks About (Option Omega 5 year backtest)"**
(11 min, 2024-11-19; youtube.com/watch?v=yJsu9PaWS7M). `transcript`.
- **Claim**: selling the at-the-money SPX straddle at 09:32 every day has a tiny edge with ugly drawdowns; buying it
  is a little worse; buying it with wings sold 0.5% away (a "reverse iron condor", really a long iron fly) is about
  break-even; the same trade only on mornings when VIX opens at least a cent below its 16:15 close "changes
  everything". 2.5% of the account a trade, commissions and 10 cents entry slippage.
- **Evidence**: equity curves only, from 2022 (daily expiries) and from 2020 (fewer expiries); no win rate or average
  read out in this video. The condition was picked on screen after the plain trade failed. The name and idea are
  credited to another trading community.
- **Our records**: R7 says SPY's same-day options are priced about right, so a buyer needs a reason worth more than
  the quote; a volatility-down open is a candidate reason we have not looked at. STRADDLE.md (single stocks, 09:45,
  0.3-delta strangles) lost 20-39% a trade on every kind of day, but that is a different trade. R1: the gap is in the
  price at the open, and a lower VIX open mostly comes with a higher SPY open, so this may be a gap condition in
  disguise.
- **Verdict**: `test` (C2 above), the data question first.

**3. Option Omega (Matt), "0DTE Isn't Only for Credit Selling (SPX 0DTE Backtest on Option Omega)"** (9 min,
2025-03-01; youtube.com/watch?v=TAG7gDSKsM0). `transcript`.
- **Claim**: the follow-up of 2. After the first video (2024-11-14 to 2025-02-20): 35 trades, still positive, capture
  rate 5.9% (4.3% for 2025 to date). From 2020: 464 trades, about two thirds won, debit $15-24 against a top value of
  about $30, average loss bigger than average win, 2020 a small down year. Leaving out Mondays raised the
  return-to-drawdown ratio from 1.7 to 1.9 (less end capital).
- **Evidence**: the 35 trades after the first video are the only out-of-sample part, and they are few. "Capture rate"
  and the ratio are the tool's own measures; no costs beyond the first video's are mentioned. Monday was dropped after
  looking.
- **Our records**: nothing on SPX/SPY long flies. Winning two thirds of the time on a debit of about two thirds of the
  top value is near break-even before costs unless the wins sit near the top; the video does not show that split.
- **Verdict**: folded into C2; the Monday cut is an `observation` only (chosen after looking).

What I take from the round: both trades that "worked" were found by changing one setting after the plain version
failed, and both are shown by people selling the tool. Each is worth one test on our own SPY prices, not more. No
rule, switch or order changed.
