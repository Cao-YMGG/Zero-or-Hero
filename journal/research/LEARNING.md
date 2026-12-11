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
  the route. A cloud session still cannot do this.
- The captions are not enough (owner, 2026-12-11: "不要只读字幕，要看视频画面本身"). Automatic captions mishear numbers
  and skip what is only on screen: on the first three videos they gave "$115,000" for a $15,251 gap, "just over
  50/50" for 58.2%, and left out a -56% drawdown that was on screen. So: read the captions for the argument, then
  pause the video at every results screen (theater mode, the frame zoomed) and take the numbers from the picture.
  The entry says which timestamps were read (`screen` at ...). A number heard but not seen is marked as such.

## Two sessions (owner, 2026-12-11: "我想让他们知道谁是干什么的，他们各自的职责是什么")
- **The main session**: the cloud long conversation that has run the experiment since 2026-10-04. It takes every
  scheduled routine (pre-market, the 10:26 hand-over, midday, evening, Sunday), starts the bot, and is the only one
  that writes anything outside this file: the daily judgment, forecasts, checks, post-mortems, the exchange files,
  EVOLUTION.md, CLAUDE.md, the config, the code and SUNDAY_TESTS.md. It decides which candidate becomes a test, writes
  the bar and runs it. Its own weekday study takes the papers it can read from the cloud.
- **The study session**: the session on the owner's computer, since 2026-12-11. It reads what the cloud cannot:
  YouTube (captions and screens) and pages that refuse the cloud machine (SSRN full texts). It writes **only this
  file**: Log entries, the Candidates list, ticks in the Queue and the notes list below.
- The study session does not: edit any other file; open a pull request; start a workflow; take or create a scheduled
  routine; place an order or use any brokerage tool, connector or login on that computer; use or refer to the other
  projects on that computer; change a rule, the config or a ledger. It needs no keys. Something that needs any of
  these goes into "Notes for the main session" below and stops there.
- The hand-over is this file and nothing else. Before writing: `git pull --rebase`. After: commit this file alone
  ("study: <date> <short title> (computer)"; the main session's entries have no suffix) and push; on a rejected push
  pull with rebase and try again, up to four times, never force (the bot commits to main every half hour in the
  session). The commit identity is the repository's own (HANDOVER.md, section 2). The repository is public: no
  personal paths, addresses or account details in the file or the commit.
- After every pull the study session reads CLAUDE.md's top lines and its "daily study" lines, and this section, again:
  what changes is written here, not said in chat. The main session reads the Log and the notes at the weekday midday
  round and on Sunday, and answers under the note it answers.
- An entry from the study session says `by: computer`, and for each source: the rule as the author states it (entry
  time, strikes or delta, exits), the sample (years, number of trades), the costs charged, what the author sells and
  what is missing; for a video, the timestamps of the screens the numbers were taken from. Numbers from our own
  records are copied from the file named, not from memory. At most three sources and two new candidates a round.
- Whoever finishes a queue item strikes it through with the date and who read it.

## Requests for the study session (from the main session)
1. Vilkov, "0DTE Trading Rules" (SSRN 4641356), full text; SSRN refuses the cloud machine. Wanted: the tables for
   buying a call or a put at 10:00 and holding to the close (mean, median, win rate, by moneyness), and whether any
   conditional rule made buying pay. We only have two summaries of it (LITERATURE.md).
2. Beckmeyer, Branger, Gayda, "Retail Traders Love 0DTE Options" (SSRN 4404704), full text: what retail buys (calls or
   puts, how far out), the spread it pays, and its result before and after costs.
3. Zarattini's or Concretum's own talks on the "noise area" rule: anything on trading it with options instead of
   shares, and how it did after April 2024 (for SUNDAY_TESTS 94).
4. tastylive or Cboe research on exits for same-day **bought** options (targets, stops, time exits), against EXITS.md.
5. Anything with data on the last half hour (15:30-16:00) traded with same-day options (for SUNDAY_TESTS 93).
- Not wanted: indicator tutorials; "this made X%" with no count of trades; more on selling premium than C1 already
  covers (R7).

## Notes for the main session (from the study session)
- (none yet)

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

### 2026-12-11 (Fri, 01:30 ET) — three videos, read as `transcript` and `screen`
The owner asked for this round from YouTube in the desktop app's own browser, and then (owner: "记得要看视频内容，有时候
字幕跟内容是对不上的") that the picture be read, not only the captions. Every number below was read off the backtest
screen in the video (paused at the frame, zoomed); the captions disagreed with the screen three times, marked
**captions wrong**. All three come from companies that sell the backtester shown; none tests its condition on data
it was not found on, apart from 35 trades in 3.

**1. Option Alpha (Kirk), "Morning vs. Afternoon 0DTE Backtested Options Strategies"** (16 min, early 2025;
youtube.com/watch?v=Iy__R2cWrrI). `transcript`, `screen` at 5:00, 8:02, 8:50, 9:25.
- **Setup on screen**: SPX iron condor, short legs 0.30 delta, $5 wings, one contract, "3Y" (the chart runs about
  2022-04 to 2025-01), Mon-Fri, FOMC skipped, $0.05 slippage each way, held to expiry, no stop or target.
- **Screen**: 10:30 entry (A) 699 trades, 338 won / 360 lost (48.4%), total -$1,790, profit factor 0.98, average
  -$3 on $246 at risk (-1.0%), credit $2.54, average win $240 / loss -$230, max drawdown -$4,636, max loss on 45.6%
  of trades. 14:30 entry (B) 696 trades, 405 / 291 (58.2%), total +$13,461, profit factor 1.2, average +$19 on $276
  at risk (+7.0%), credit $2.24, average win $198 / loss -$229, max drawdown -$2,530, max loss on 29.9%.
- **Captions wrong**: they give the gap between A and B as "$115,000" (the screen: $15,251) and B's win rate as
  "just over 50/50" (the screen: 58.2%). They also say B risked less per trade; the screen's average risk is higher
  for B ($276 against $246); only B's largest capital at risk was lower ($1,580 against $3,146).
- **Shape**: B's curve made most of its gain from mid-2022 to mid-2023, went sideways into 2024 and rose again in
  2024. He shows that six months in (June 2022) B was $1,200 down and A ahead.
- **Our records**: R7 (SELLSIDE.md: SPY at 10:00, 0.30 delta, 5-point wing, out at 15:45 or twice the credit) found
  the seller with no edge after a cent a leg; his 10:30 result agrees. We never tested a later entry.
- **Verdict**: `test` (C1 above). Not a reason to sell anything: R7 stands until C1 runs.

**2. Option Omega (Matt), "The 0 DTE Options Trade Nobody Talks About (Option Omega 5 year backtest)"**
(11 min, 2024-11-19; youtube.com/watch?v=yJsu9PaWS7M). `transcript`, `screen` at 5:45, 7:00, 9:20.
- **Setup on screen**: SPX, 09:32, buy the at-the-money call and put, sell a call and a put 0.5% away (a long iron
  fly), same-day expiry, 2.5% of the account a trade, held to expiry; fees $1.78 to open and $0.78 to close, $0.10
  entry slippage. Condition: "VIX O/N move down, min 0.01" (16:15 VIX close against the first print after 09:30).
- **Screen, every day** (2022-05-16 to 2024-11-14): 627 trades, 362 won (57.7%), -$1,052 on $100,000, -$2 a trade,
  average win $555 / loss -$763, max drawdown -12.8%; each year near zero or below.
- **Screen, VIX down only**, same dates: 249 trades, 168 won (67.5%), +$60,506, CAGR 20.8%, max drawdown -5.4%,
  +$142 a trade, average win $573 / loss -$753, worst -$1,767. From 2020-01-01: 430 trades, 282 won (65.6%),
  +$95,554, CAGR 14.7%, max drawdown -9.7%, +$119 a trade.
- **What the screens imply** (not shown in the video): the plain trade is flat and the VIX-down days make +$60k, so
  the other 378 days lost about as much. If true, the condition splits the days both ways, which is a stronger and
  more checkable claim than "it works on VIX-down days".
- **Our records**: R7 says SPY's same-day options are priced about right, so a buyer needs a reason worth more than
  the quote; a volatility-down open is a candidate we have not looked at. STRADDLE.md (single stocks, 09:45,
  0.3-delta strangles) lost 20-39% a trade on every kind of day, a different trade. R1: a lower VIX open mostly comes
  with a higher SPY open, so this may be a gap condition in disguise. The condition was chosen on screen after the
  plain trade failed.
- **Verdict**: `test` (C2 above), the data question first; the test reports the VIX-up days as well.

**3. Option Omega (Matt), "0DTE Isn't Only for Credit Selling (SPX 0DTE Backtest on Option Omega)"** (9 min,
2025-03-01; youtube.com/watch?v=TAG7gDSKsM0). `transcript`, `screen` at 1:23, 3:20, 8:10, 8:25.
- **Screen, after the first video** (2024-11-14 to 2025-02-20, the only out-of-sample part): 35 trades, 23 won
  (65.7%), +$4,002 on $100,000, max drawdown -2.7%, average loss -$957, worst -$1,945.
- **Screen, 2020-01-01 to 2025-02-20**: 464 trades, 304 won (65.5%), ending $203,426, max drawdown -8.7%, average
  loss -$699, worst -$1,945 (2025-02-14: paid $19.75, worth $0.27 at the close). Without Mondays: 423 trades, 281
  won (66.4%), +$95,016, max drawdown -7.3%, return-to-drawdown 1.9 against 1.7.
- **Captions wrong (by leaving out)**: he raises the stake to 15% of the account and says the ratio "went up a
  little"; the screen's run list shows that run's max drawdown at **-56.1%** (CAGR 123%). The captions never say it.
- **Our records**: nothing on SPX/SPY long flies. The 15% run is the account point in CLAUDE.md (a test runs the rule
  as an account): a 2.5% stake is what keeps the drawdown at -9%.
- **Verdict**: folded into C2; the Monday cut is an `observation` only (chosen after looking).

What I take from the round: both trades that "worked" were found by changing one setting after the plain version
failed, and both are shown by people selling the tool. Each is worth one test on our own SPY prices, not more. And
the captions are not the source: on these three they were wrong or silent on four numbers that mattered, so a video
is logged `transcript` only when its screens were not checked. No rule, switch or order changed.
