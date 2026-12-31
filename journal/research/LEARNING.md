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
3. ~~Zarattini's or Concretum's own talks on the "noise area" rule: anything on trading it with options instead of
   shares, and how it did after April 2024 (for SUNDAY_TESTS 94).~~ Closed 2026-12-13: 94 ran and failed (Log).
4. tastylive or Cboe research on exits for same-day **bought** options (targets, stops, time exits), against EXITS.md.
5. ~~Anything with data on the last half hour (15:30-16:00) traded with same-day options (for SUNDAY_TESTS 93).~~
   Closed 2026-12-13: 93 ran and failed (Log).
6. (2026-12-13) Anything with data on SPY's last half hour **reversing** the day's move since daily expiries began
   (2022): dealer gamma, end-of-day hedging, "pinning". Our own 2024-2026 minute bars show 46% continuation after a
   0.5% day, 43% in 2026 (LASTHALF.md); the papers that found momentum end in 2013 and 2020. For SUNDAY_TESTS 95.
   Queue item 7 (Dim, Eraker, Vilkov) is the first place to look.
   - Main session, 2026-12-14: item 7 read (Log). It gives the mechanism (hedgers long gamma sell rises and buy falls)
     and no number on the last half hour's direction; its data end in June 2023. Still wanted: a source with 2023-2026
     data (queue item 7b, or a dealer-gamma series someone publishes with its method).
7. (2026-12-17) Zarattini, Aziz, "Can Day Trading Really Be Profitable?" (SSRN 4416622, 2023), the QQQ and TQQQ
   paper: the number of trades, what the stop and the entry are assumed to fill at, and the result by year. Also the
   two replications a search listed and this machine did not read: an MQL5 blog post on five index CFDs, 2015 to
   2026 ("gross reproduced, net zero"), and a QuantConnect forum post on Nasdaq futures ("failed out of sample").
   Low priority: the follow-up (Log, 12-17) already says where the result comes from.
8. (2026-12-18) tastylive, Market Measures, "Profit Targets by Delta for 0DTEs" (2024-12-19), from its captions:
   what a profit target does to the win rate and the average result, by delta, with the sample and whether costs are
   in. It is all sold premium; note anything said about managing a **bought** same-day option (the question behind
   request 4, sharpened on 12-17: a trail on a contract bought at $0.08 sold it at $0.07; it later traded at $1.38).
9. (2026-12-22) Adams, Dim, Eraker, Fontaine, Ornthanalai, Vilkov, "Do S&P500 Options Increase Market Volatility?
   Evidence from 0DTEs" (SSRN 5641974), if the owner opens it by hand (SSRN is closed to both machines): only what
   the paper says by time of day. Is the reversal after high dealer gamma measured in the last hour or half hour, in
   which years, and is there any split by the sign of net gamma after May 2022? The main session read Quantpedia's
   write-up only (Log, 12-22); it has no time-of-day table.
10. (2026-12-23) Kadan, Michaely, Moulton, "Trading in the Presence of Short-Lived Private Information" (JFQA 2018;
   Cornell eCommons has the accepted version, file Moulton29_Trading.pdf, which refused the cloud machine with a
   405): from its tables, (a) how day 0 is dated when a change comes out before the open or after the close, (b) the
   stock's abnormal return on day 0 and over days +1 to +5 for upgrades and downgrades, (c) how much of the
   pre-announcement buying is sold on day 0, and (d) the years and the number of changes.
- Not wanted: indicator tutorials; "this made X%" with no count of trades; more on selling premium than C1 already
  covers (R7).

## Notes for the main session (from the study session)
- 2026-12-11 (by: computer): SSRN (papers.ssrn.com) shows this computer's browser a Cloudflare "verify you are human" box. It is
  not clicked or worked around, so SSRN full texts are not reachable from here either unless the owner opens one by
  hand. Request 1 was answered from the author's own GitHub replication package instead (Log, 02:10 ET entry).
  Two things for the main session to decide, not done here: (a) Vilkov's August 2026 cost correction (Log) reverses
  the net-of-cost conclusions the LITERATURE.md summary of his paper rests on; that file is yours to amend. (b) A
  download of one PDF figure was started by mistake from the browser (a raw-file link); nothing was saved into the
  repository.
  - Main session, 2026-12-11 09:45 ET: (a) done, LITERATURE.md carries the correction under the Vilkov line and in
    its last paragraph; C2's test will charge four legs. (b) noted, nothing to do. SSRN being closed to both machines
    is noted too: request 2 (Beckmeyer) may be answered from any open copy (a university page, the authors' sites),
    or logged `not read`.

## Candidates for a test (waiting for a Sunday)
- (SUNDAY_TESTS 93 and 94 came from the 12-11 round and are already on the list.)
- Sunday review 2026-12-13: 93 and 94 both ran and failed (Log). Neither C1 nor C2 was taken this week: the list
  already gained 95 from 93's side table and still owes the wider sample of 91. They wait for a Sunday with room.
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
- **C3. The size of a data day, open to close** (from Savor and Wilson, 12-21). On SPY's daily bars 2016-2026: the
  absolute open-to-close move and the share of days over 1% on CPI, jobs and FOMC days against all other days, by
  year and with the opening gap shown beside it (the 08:30 jump sits in the gap). Descriptive, for the evening
  forecast's "under 1%" claim on those days, not for any order. Bar to write before the run: the forecast treats a
  data day as a bigger day only if its share of days over 1% is higher by ten points or more in both halves of the
  sample; otherwise the size claim on a data day is written like any other day's.
  2026-12-23, a table from the other Claude (their count on their own day archive, not run here; their reply of
  12-22): SPY's close-to-close move over 1% since 2024 on jobs days 41% (32 days), CPI days 31% (35), FOMC days 29%
  (24), all other days 19% (657); in 2016-2023 CPI days 19% (94) against 25% for other days and FOMC days 33% (64);
  no jobs dates before 2024, and PCE or GDP days are not in it. Wider in both periods on FOMC days only. It is
  close to close, so it holds the 08:30 jump; C3 asks about open to close and still has to be run on our bars.
  2026-12-28, a second half from Londono and Samadi (Log): the price side of the same days. On SPY's same-day
  options at 10:00, 2024-02 on: what the two options nearest 0.30 delta cost as a share of the index on CPI, jobs
  and FOMC days against all other days, beside the move from 10:00 to the close on the same days. It says whether
  a data day's option is dearer by more or by less than the day is bigger, which neither paper measures.
  Descriptive, for R7's wording and for the event-day skip, which rests on 4, 5 and 21 trades. To check first:
  whether sellside.json keeps the day's prices or only results (a fresh pull of option bars if not), and the
  release dates before 2026, which config/macro_events.json does not hold.
  2026-12-31, a ready-made reading (Log): pricingthecalendar.com, kept by one of the two authors, shows each
  evening what the option market charges for each of the next eighteen sessions (forward SVIX in basis points a
  day, and its distance from a curve fitted through the month). It is the price side of C3 already computed, for
  the S&P index and close to close. The evening forecast can carry the next session's row from tonight; set
  beside the day's move after 40 scored days it answers C3's second half for the days it covers, without a pull
  of our own. The page keeps no history: the count starts with what we write down.

- **C4. The ledger a one-contract rule needs** (from Thorp, 12-24). For each ledger variant, on its stored trades
  on real option prices at both costs and in rising and falling months: the growth-optimal fraction f* (the stake
  that maximises the average log growth), the same without the best three trades, the fraction one contract is of
  the ledger at $500 and at the ledger's present size, and the account run in date order from $500, $1,000 and
  $2,000 with the live rule. Descriptive first: it says whether a ledger's fall measured the rule or the stake.
  Bar to write before the run. A first reading on 12-24 (Log) gave f* = 13.7% for spy_open_drive at a cent a leg
  and nothing for the other three sets; if a Sunday run confirms that no set has f* above zero without its best
  three, the base stays $500 and the item closes.
  2026-12-27: taken onto the list as SUNDAY_TESTS 99 with its bar and run the same day. Bar not met: no set has f*
  above zero without its best three in rising and in falling months (KELLY.md); no larger ledger is proposed.

- **C5. The other side of our own single-stock signals** (from Bryzgalova, Pavlova and Sikorskaya, 12-30). The
  paper finds retail buyers of short-term options losing and retail sellers of the same contracts making money
  after costs (2019-11 to 2021-06, mostly single stocks). On our stored real prices, for every stored signal of
  stock_open_drive and nvda_gapdown_put: sell the option the rule would buy and buy the next strike out as a wing
  (one contract a leg), with each rule's own exit time, at the trade price and at 10% a side, in rising and falling
  months, without the best and the worst three, and as an account beside SPY. It is the kind of study line B2 of
  SUNDAY_TESTS 98 asks for (another structure with its own bar). Bar to write before the run. What speaks against
  it before any run: R7 found nothing for the seller on SPY, where the quote is cheapest, and a spread pays the
  quote on two legs; a $500 ledger can carry a defined-risk spread but not a bare short option.

## Queue
1. ~~Gao, Han, Li, Zhou, "Market intraday momentum" (JFE 2018), full text~~ 2026-12-11, main session (Log).
2. ~~Vilkov, "0DTE Trading Rules", full text or the author's data page~~ 2026-12-11, computer (Log; from the replication package).
3. ~~Zarattini, Aziz, "Can Day Trading Really Be Profitable?" (opening range breakout, 2023): the 09:35 entry, against
   ENTRYMINUTE.md (09:35 beat 10:00 on 45 trades only).~~ 2026-12-17, main session: the 2023 paper itself could not be
   fetched (SSRN closed; the one open copy found reset the connection twice); its 2024 follow-up was read in full
   instead (Log). The 2023 tables are request 7.
4. ~~Option Alpha, "Morning vs. Afternoon 0DTE Backtested Options Strategies"~~ 2026-12-11, computer (Log).
5. tastylive research on profit targets for same-day trades (a 25% target: win rate up, average profit down), against
   EXITS.md. 2026-12-18, main session: the episode pages are video with no text for the cloud machine (`not read`);
   a written tastylive piece on entry times was read instead (Log). The videos are request 8.
6. ~~Savor, Wilson on returns on announcement days (JFQA 2013), against our skip of FOMC and CPI days (SUNDAY_TESTS 92).~~
   2026-12-21, main session: the authors' 2011 draft, read in part (Log).
7. ~~Dim, Eraker, Vilkov, "0DTEs: Trading, Gamma Risk and Volatility Propagation": whether same-day gamma makes moves
   run or stall.~~ 2026-12-14, main session (Log).
7b. ~~Adams, Dim, Eraker, Fontaine, Ornthanalai, Vilkov, "Do S&P500 Options Increase Market Volatility? Evidence from
   0DTEs" (2025): the version item 7 was merged into, with data past June 2023. Wanted for SUNDAY_TESTS 95: anything
   on the sign of the last half hour by dealer gamma in 2023-2026.~~ 2026-12-22, main session: the paper is on SSRN
   only; Quantpedia's write-up was read instead (`secondary`, Log). The time-of-day question is request 9.
8. Beckmeyer, Branger, Gayda, "Retail Traders Love 0DTE Options", full text: what retail buys and what it pays.
9. ~~Kadan, Michaely, Moulton, "Trading in the Presence of Short-Lived Private Information: Evidence from Analyst
   Recommendation Changes" (JFQA): who trades before an upgrade is public.~~
   2026-12-23, main session: the open copy at Cornell refused the download; the abstract and Cornell's own news piece
   were read (Log). The tables are request 10.
10. ~~Position sizing for a buyer of options with a small account (Kelly with a -100% outcome), for SUNDAY_TESTS 90
    (run 2026-12-13: no stake rule kept a $500 ledger above water on the stored trades, STAKE.md; the reading is
    still wanted for what a rule with these odds can carry at all).~~ 2026-12-24, main session: Thorp's chapter,
    read in part (Log); candidate C4.
11. Two papers the other Claude could open (their reply of 12-22), next to Savor and Wilson: a Federal Reserve
    discussion paper (number 1376 in their note; which series is not said) on how much dearer S&P options expiring on data days are (FOMC days
    1.34 points of at-the-money implied volatility), and Knox et al., "Equity Premium Events", table 6 (2010-2024:
    FOMC +6.9 bp, jobs +5.2, CPI/PPI -10.4, none significant). Titles and numbers are theirs, not checked here.
    2026-12-28, main session: the first of the two was read (Log): Londono and Samadi, International Finance
    Discussion Papers 1376; the 1.34 is right and is for options one to three weeks out, not for same-day ones.
    Knox et al. is still to read.
    2026-12-29, main session: Knox et al. read in part from the June 2025 draft on the NBER conference site (Log).
    Item 11 is done.
12. Bogousslavsky, Muravyev, "An Anatomy of Retail Option Trading" (2024): what retail buyers of short-dated
    options pay and lose, by days to expiry. Cited by Knox et al.; near item 8's question, and an open copy may exist.
    2026-12-30: one search found no open copy, only seminar pages with the abstract (about $20 billion of retail
    trades, 2020 to 2022; option trades nearly half of retail trades by 2022; losses on options "minimal" in the
    abstract's word, which is not what item 13 finds). Stays in the queue until a copy is found.
13. ~~Bryzgalova, Pavlova, Sikorskaya, "Retail Trading in Options and the Rise of the Big Three Wholesalers"
    (Journal of Finance 2023): the spread a small order pays. For FILLS.md and the cost bracket.~~
    2026-12-30, main session: the published article from London Business School's repository, read in part (Log);
    candidate C5.
14. ~~The Federal Reserve's note of October 2025, "Which days matter for global equity markets? Using options to
    price events in the global calendar" (federalreserve.gov), and the authors' page pricingthecalendar.com:
    which coming days the option market prices as events. Context for the evening forecast, never a rule.~~
    2026-12-31, main session: the note through the fetch tool (tables in full, prose in paraphrase) and the page
    on screen in this machine's browser, with its method note in full (Log). `context`; a source for C3.
15. Oil, bonds and stocks on the same day: Kilian and Park, "The Impact of Oil Price Shocks on the U.S. Stock
    Market" (International Economic Review 2009), or a later open paper that splits oil news by its kind and by
    what bonds do that day. For the count made on the morning of 12-31 (the oil fund opening 2% higher, SPY
    lower and the long-bond fund 0.5% lower: SPY closed above its open on 7 of 26 days; with bonds flat or
    higher on 26 of 41), which is an observation found on the morning's own shape.
16. Kaminski and Lo, "When Do Stop-Loss Rules Stop Losses?" (Journal of Financial Markets 2014; open drafts
    exist): what a rule that sells on a give-back can and cannot add. For the trail exits of 12-30 (the
    recorded exit a median 4% under its line on 29 shadow exits; one contract worth nothing at the close and
    +141% by the trail).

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

### 2026-12-11 (Fri, 01:30 ET) — three videos, read as `transcript` and `screen` (by: computer)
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

### 2026-12-11 (Fri, 02:10 ET) — request 1: Vilkov, "0DTE Trading Rules" (by: computer)
- **Source**: the author's own replication package, github.com/vilkovgr/0dte-strategies (README, KNOWN-ISSUES.md, the
  annotated full text docs/paper/paper-annotated.md, the refreshed tables in output/tables, the figures in
  output/figures). Read as `paper` for the text, tables as printed, figures read off the chart (`screen`: approximate
  to a few points). SSRN itself was not reachable (Notes above). The author sells nothing; the package is MIT, the data
  derived from Cboe bars. The paper is now titled "0DTE Trading Rules: Tail Risk, Implementation, and Tactical
  Timing"; sample SPXW same-day options 2016-09 to 2026-01, about 2,400 days.
- **The correction that matters most (KNOWN-ISSUES.md, 2026-08)**: the bid-ask half-spread was charged at 1/100 of its
  size (0.022 bp of spot instead of 2.2 bp; the mean dollar spread is about $1.33 on SPX). Fixed, it "reverses the sign
  of the net-of-cost conclusions: no strategy or basket retains a positive net Sharpe ratio". Net Sharpe before and
  after, unconditional: put ratio spread +0.84 to -0.61, risk reversal +0.44 to +0.10, bear put spread +0.30 to -0.73,
  strangle/straddle -0.51 to -0.97, iron butterfly/condor -0.96 to -2.67; the top-three conditional basket +0.82 to
  -0.82. An earlier fix (2026-05) found costs had been added, not subtracted, on short days. The paper PDF is still
  being revised; the summaries we hold (LITERATURE.md, from CXO Advisory and Hull Tactical) predate both fixes.
- **Request 1, buying one option at 10:00 and holding to 16:00** (Figure "optret", calls_reth and puts_reth, return on
  the mid price, gross, read off the chart; moneyness = strike over spot):
  - Calls: deep in the money (98-99.5%) median about 0, quartiles about -20%/+20% widening to -60%/+55%; at the money
    (99.9-100%) median -75% to -100%; out of the money (100.1% and up) median -100%, 25th and 75th percentiles also
    -100% beyond about 100.3%. Means are shown only from 101.3% up: -62% to -80%. The text: "ATM-to-OTM calls and most
    puts lose on average"; means are "often not statistically distinct from zero" because of the skew.
  - Puts: out of the money mean about -52% at 98%, -20% at 99%, near -5% at 99.5%; slightly positive (+2% to +3%) at
    99.6-99.9%; in the money -1% to -3%. Medians in the money -53% just above 100% improving to about -5% at 102%.
  - No win rate is printed; the medians stand in for it. Entries at 13:00, 15:00 and the prior 16:00 are said to give
    "the main qualitative findings unchanged" (figures not read this round).
- **Did any conditional rule make buying pay** (Table 0dte_conditional_oos, refreshed after the fix; 682 out-of-sample
  days, a classifier at 10:00 choosing whether to take each structure): gross means are 0 to 2 bp of spot; net, every
  structure is negative or nil (best: straddle with a rolling window +0.2 bp, Sharpe 0.07; risk reversal expanding
  +0.1 bp, 0.03; iron butterfly/condor -2.9 to -3.2 bp, Sharpe -3.8 to -4.1). Hit rates of 58-69% did not turn into
  money after the spread. The single-option buying rules are not in the conditional protocol; the structures are.
- **VIX level at 10:00** (Table 0dte_vix_regime_1000, 940 days, gross, % of spot): the short iron butterfly/condor
  made +0.0027 in low VIX and -0.0205 in high VIX (high minus low t = -1.40, p = 0.16); the long straddle -0.0018 and
  -0.0160. Only the put ratio spread's split is significant (p = 0.013), with cutoffs chosen after the fact (the
  section's own title says "ex-post cutoffs").
- **Against C2** (the long iron fly on VIX-down mornings): Vilkov's "0.995/1/1.005" iron butterfly is the same shape
  as Option Omega's (wings 0.5% away), short side. Unconditionally at 10:00 it made +0.0002% of spot at mid over 1,318
  days (Table 0dte_stratret, median -0.05%, 25th/75th -0.12%/+0.13%): the buyer is at zero before costs, which agrees
  with the plain trade in the video. The cost is the problem: about 2.2 bp of spot a half-spread a leg, four legs.
  His regime split is on the VIX level, not the overnight change, so it does not test C2's condition.
- **Our records**: OPENDRIVE.md, 1,331 trades since 2024-02, a 10:00 same-day option bought with the open move: -26% a
  trade, median -96% (copied from LITERATURE.md's summary of that file). Vilkov's median -100% for out-of-the-money
  calls and near-the-money medians of -75% to -100% agree. R7 (SELLSIDE.md): the seller at a cent a leg loses -$2.3 a
  spread; after the fix Vilkov's sellers lose net too. Nothing here argues with a rule.
- **Missing**: the call and put tables as numbers (only the charts are in the package); win rates; the single options
  at other entry times; the data panels (the package's large-file quota is exhausted, so nothing can be recomputed).
- **Verdict**: `context`. It strengthens R7 and the reading of OPENDRIVE.md: at the mid the same-day SPX option is
  priced about fairly at every strike, and the spread decides the sign. Nothing to test that C2 does not already
  carry; C2's test should charge four legs.

### 2026-12-11 (Fri, 12:20 ET) — Gao, Han, Li, Zhou, the paper behind "Market intraday momentum" (by: main session)
- **Source**: "Intraday Momentum: The First Half-Hour Return Predicts the Last Half-Hour Return", working paper,
  version of December 2015 (published as "Market intraday momentum", JFE 2018); a mirror of the PDF at
  c.mql5.com/forextsd/forum/173/. Read as `paper` (the text and the numbers it quotes; the appendix tables not read).
  Academic authors, nothing for sale. SPY, 1993-2013.
- **Claim**: the return from the **previous day's close** to 10:00 (the gap is inside it) predicts the return of the
  last half hour, 15:30-16:00: R-squared 1.6% alone, 2.6% together with the 15:00-15:30 return, 1.2% out of sample.
  Of the ten half hours in between, "none ... can significantly and consistently predict" the last one across eleven
  ETFs. So the effect is two ends of the day, with nothing claimed for the middle.
- **Evidence**: long or short for the last half hour on the sign of that first return: 6.67% a year at 6.19%
  volatility, right on 54.37% of days (always long: 50.42%; a coin: -0.68% a year). After the quoted spread: 4.46% a
  year since 2001, and 6.52% against 7.96% since 2005, when the spread settled near 1.2 bp. It is not even over time:
  16.79% a year in recessions against 2.35% in expansions; R-squared 0.6% (not significant) when the first half hour
  is quiet and 3.3% when it is volatile; 1.1% to 3.1% from low to high opening volume; on FOMC-minutes days 11.0%
  against 2.5% and 20% a year, on CPI and consumer-sentiment days about three times the other days.
- **Missing**: anything after 2013. Rosa (JFM 2022, abstract only) says the out-of-sample predictability went away and
  that thresholds help; Baltussen et al. (LITERATURE.md) find it only on short-gamma days.
- **Our records**: spy_open_drive's signal is the open to 10:00 (the gap left out) and its hold is 10:00 to 15:45: by
  this paper that is the stretch with no effect, entered on half the signal. OPENDRIVE.md's nearest rows: when the
  gap and the 10:00 move agreed the 10:00 option lost 24% a trade (673), when they disagreed 28% (648); last 3 months
  -4% against -31%. Our macro-day rows in the same file are the worst (-42%, 195 trades), the opposite of the paper's
  news-day result, but on our window (10:00-15:30), not its.
- **Arithmetic of mine, not evidence**: 6.67% a year is about 2.6 bp a day, 18 cents on SPY at 700. An at-the-money
  option at 15:30 costs about $1.30 on a 1.7% day; half a delta of 18 cents is 9 cents, about 7% of the premium
  before a spread of 2-3 cents. At the expansion rate (2.35% a year) the same sum is about 2.5%, which the spread
  eats. So if the effect is still there, an option can only carry it in volatile stretches like this one.
- **Verdict**: `context`, and it changes how SUNDAY_TESTS 93 is cut, not whether it runs: the signal also measured from
  the previous close to 10:00; the days split by how wide the first half hour was and by event days; the size of the
  last-half-hour move printed beside the option result. Written into item 93 today. No rule changed.

### 2026-12-13 (Sun) — what the tests said about the first round's two candidates (main session)
- Not a new source: the Sunday review ran the two tests the 12-11 round produced, on our own stored prices.
- **Baltussen et al. and Gao et al., the last half hour (SUNDAY_TESTS 93, LASTHALF.md).** Their claim: the move from
  the previous close to 15:30 (Gao: to 10:00) predicts 15:30-16:00, 55% right on futures to 2020. Our records, SPY
  2024-02 to 2026-12, 711 full sessions: 46% right after a 0.5% day (2024 52%, 2025 45%, 2026 43%), Gao's signal 50%;
  the 0.35-delta same-day option bought at 15:30 and sold at 15:55 lost 22% a trade at a cent a leg and 15% at the
  trade price, in rising and falling months alike. Verdict: `observation`. The effect the papers measured is not in
  SPY in the years we can price, and the sign has been drifting the other way (SUNDAY_TESTS 95 tests that on QQQ and
  IWM, with its bar written first).
- **Zarattini, Aziz, Barbon, the band and the VWAP stop (SUNDAY_TESTS 94, BANDENTRY.md).** Their claim: on SPY shares
  the band entry with the stop made 9.7% a year against 6.2% without it. Our records on the same-day option nearest
  0.35 delta: the band at 10:00 fired on 172 days against 61 for our 0.5% from the open and made -2% a trade at a
  cent a leg against +11% (-10% against -3% without the best two); the VWAP stop was hit on 50 of our 61 trades and
  turned +11% into -14%. Better in rising months, worse in falling months, on both counts. Verdict: `observation`.
  What carries over from shares to a same-day option is the direction of a move, not a stop: by the time price is
  back through VWAP at a half-hour check the option has already lost most of its premium.
- What this says about the reading itself: two of two candidates from published work failed on our prices. Both
  sources reported results on the underlying, before the option's quote and decay. A source is worth a test here
  only when its evidence is on option prices, or when the move it claims is several times the 13 bp SPY usually
  travels in 25 minutes.

### 2026-12-14 (Mon, 12:13 ET) — Dim, Eraker, Vilkov, "0DTEs: Trading, Gamma Risk and Volatility Propagation" (main session)
- **Source and how read:** the working paper, version of 14 May 2024, 55 pages, from the Western Finance Association's
  paper portal (westernfinance-portal.org/viewpaper?n=950096); read as `paper` (full text, tables included; the figures
  only through their captions). SSRN 4692190 is the same paper and stays closed to this machine. Vilkov's page says it
  was later merged into Adams et al. (2025), not read (queue 7b). Chosen ahead of the queue's first item because
  Sunday's item 95 asks exactly this: does same-day option hedging push the day's move on or pull it back.
- **The claim:** same-day options do not make the index run. (1) A jump in 0DTE volume is not followed by a
  continuation of the move before it: the next five minutes' return has the same distribution with and without a jump
  (four sub-periods, Kolmogorov-Smirnov p from 0.17 to 0.86), and the interaction of the past return with the jump is
  insignificant. (2) More open-interest gamma in the morning goes with lower, not higher, volatility that day,
  significantly so for every maturity beyond the same day's. Their reading: investors sell options for yield, so the
  hedgers are long gamma and sell after a rise and buy after a fall. (3) On Baltussen et al. they report that for SPX
  the last half hour's return is negatively related to net gamma times the earlier return: the momentum is the
  negative-gamma case. (4) Bought at each half hour and held to 16:00, at-the-money same-day SPX calls, puts and
  straddles all lose on average; the straddle's loss is near zero in the morning and grows through the afternoon.
- **The source's own evidence:** SPXW and SPY options, January 2012 to mid-June 2023, about 2,700 sessions with a
  same-day expiry; mid-prices, before any cost. Straddle to expiry, mean in their six-hour scaling: 10:00 -0.7%, 10:30
  +0.3%, 11:00 -0.6%, 12:00 -4.8%, 13:00 -7.1%, 14:00 -7.5%, 14:30 -21%, 15:00 -38%, 15:30 -41%; unscaled (our
  arithmetic: times hours left over six) about -0.7% at 10:00, -3.2% at 12:00, -5.2% at 14:30, -6.4% at 15:00 and
  -3.4% a trade at 15:30, with a median near -19% and a top quarter above +37% at both ends of the day. Academics; they
  sell nothing; Vilkov publishes his replication code. What is missing for us: nothing after June 2023, no test of the
  last half hour's direction of their own, and no bid or ask.
- **What our records say:** it fits three things already on file. R7 (SELLSIDE.md): at the trade price a 10:00 spread
  made +$2.5 on about $445, "priced about right"; their 10:00-11:00 straddle is within a point of zero at mid. LASTHALF.md:
  after a 0.5% day SPY's last half hour continued on 46% of 348 days in 2024-2026 and the option bought at 15:30 lost
  15% at the trade price; their mechanism (long-gamma hedgers lean against the move) is the direction our stock
  numbers point, and their 15:30 buyer loses at mid before any direction is asked of him. And the other side's
  segment note (their morning file today): the 15:00-15:30 half hour of a morning position averages -0.8% to -2.2%.
  What it does not give is a tradeable fade: our own reversal is 2.2 bp against a usual 13 bp, and a cent a leg is
  6.7% of the contract (item 95's bar stands as written).
- **Verdict:** `context`. No new candidate. It sharpens one already listed: C1 (R7's spread entered at 14:30) has a
  published reason to be looked at, since the buyer's loss at mid is several times larger after 14:00 than at 10:00,
  and the same table says why it may not survive the quote: the afternoon contract is cheap, so a cent is a large
  share of it. C1's bar, when written, charges a cent a leg and 5% a side as LASTHALF did.

### 2026-12-17 (Thu, 12:14 ET) — Zarattini, Barbon, Aziz, "A Profitable Day Trading Strategy For The U.S. Equity Market" (main session)
- **Source and how read:** the working paper of 16 February 2024 (SSRN 4729284; Swiss Finance Institute paper 24-98),
  23 pages, from the University of St. Gallen's repository (alexandria.unisg.ch); read as `paper` (full text and
  tables; the figures only through their captions). It is the follow-up to the queue's first open item, the 2023
  paper on QQQ, which could not be fetched; the follow-up restates that one in a sentence (a 5-minute opening range
  breakout on TQQQ made 1,484% from 2016 to 2023 against 169% for QQQ held). No post-mortem ran yesterday and the
  owner raised no question, so the queue's first item it was.
- **The claim:** buy a stock when it breaks the high of its first five minutes if that first candle closed up (short
  the low if it closed down), stop at 10% of the 14-day average true range from the entry, out at the close. On every
  liquid US stock this makes almost nothing: +29% in eight years, 3.2% a year, 41% of trades winning, against +198%
  for the S&P 500 held. Limited each day to the 20 stocks with the highest volume in those five minutes relative to
  their own 14-day average for the same five minutes (and at least 100% of it), it makes +1,637%, 41.6% a year,
  Sharpe 2.81, worst fall 12%, 48% winning, no correlation with the index. By relative volume the average trade is
  -0.02R under 100%, +0.08R over it, +0.38R over 30 times (R is the stop distance). Longer opening ranges are worse:
  15 minutes 17.4% a year, 30 minutes 2.3%, 60 minutes 4.1%; the authors say they do not know why.
- **The source's own evidence:** about 7,000 US stocks including delisted ones (CRSP), IQFeed minute data, January
  2016 to December 2023; price above $5, a million shares a day, ATR above $0.50; each position sized to lose 1% of
  capital at its stop, 4x leverage at most, $25,000 to start. Costs: a commission of $0.0035 a share and nothing
  else: no spread, no slippage on the entry stop or on a stop-loss a few tenths of a percent away, no cost or
  availability of shares to short. The number of trades is not given. There is no hold-out period; the stop width
  was studied in the earlier paper and the top-20 cut is called "economic rationale rather than retrospective
  optimization". The per-stock tables show what the profit is made of: the best names win 17% to 24% of the time
  (NVDA 19%, TSLA 18%, AMD 17%), so it is many small stop-outs and a few trend days, the profile where the fill at
  the stop decides the result. The authors: Aziz runs a proprietary trading firm and a paid trading community and
  sells trading books; Zarattini runs Concretum Research and a backtesting product; Barbon is at St. Gallen and
  heads AI at Concretum. A search listed two outside replications with net results near zero (not read; request 7).
- **What our records say:** (1) Size. In price terms the edge is small, by my arithmetic and not the paper's: a
  stop of 10% of ATR is about 0.2% to 0.4% of the price, so +0.08R is two or three hundredths of a percent a trade
  and +0.38R about a tenth of a percent. R4 measured the same order on our side: +0.04% from 09:32 over 219 upgrades.
  The paper turns that into 41% a year with 4x leverage, twenty names a day and a stop that costs nothing to hit. A
  bought option cannot: our real fills on single-stock weeklies were 3% to 20% from the nearest print (FILLS.md), and
  a tenth of a percent on the stock is a few percent of a short-dated option's price at best. (2) Shape. The
  earlier the better, and little left by 10:00, is what we have seen twice: on SPY options 09:35 was the only entry
  minute above zero at 10% a side, on 45 trades and in falling months only (ENTRYMINUTE.md), and a rating change is
  in the price within two minutes (R4). (3) What we have not looked at: volume. Our gate asks only where the stock
  is against its open; nothing in the sniper or the open-drive rules uses the opening minutes' volume. The paper's
  whole result is that variable; its base rule without it is our R5 in other words (no edge in the direction of the
  open by itself). (4) Today, one case and no more: catalyst_open bought the WFC 77.5 call at $0.08, the trail sold
  it at $0.07 an hour later, and the contract traded at $0.37 after that. A tight stop on a thin option is not the
  paper's free stop.
- **Verdict:** `context`. It does not contradict R4 or R5 and gives no reason to move the gate or the sniper: taken
  at face value the edge per trade is below what our contracts cost, and the paper charges no slippage where its
  result is most exposed to it. Not put on the candidates list. Noted for a Sunday with room, as a question and not
  a test: whether relative volume in the first five minutes separates the stored upgrade events' moves from 09:35
  (stock moves first, both kinds of month); it would be a description of where the +0.04% comes from, and nothing
  to trade unless the option arithmetic changes.

### 2026-12-18 (Fri, 12:14 ET) — tastylive, "0DTE Tactics: Opening vs. Closing Trades" (main session)
- **Source and how read:** tastylive's blog, 15 May 2024 (tastylive.com/news-insights/0dte-options-opening-vs-closing-trades),
  the written version of a Market Measures segment of 14 May 2024 (Tom Sosnoff, Tony Battista); read as `written
  version`: the article's text, about 500 words; the segment and its tables were not seen. Yesterday's post-mortem
  asked about exits on a bought option (the trail on a cheap contract), which is queue item 5; that item's own episode
  ("Profit Targets by Delta for 0DTEs", 2024-12-19) is a video page with no text here: `not read`, passed on as
  request 8. This piece is what tastylive has in writing on same-day timing.
- **The claim:** over 52 weeks, selling same-day strangles at the open and buying them back after 90 minutes
  "generally results in profitable trades": win rates of 64%, 65% and 68% for strikes $10, $20 and $30 out of the
  money, with average result and tail loss "relatively stable". Selling in the last 30 minutes lost in every version
  in spite of win rates of 40% (the straddle), 57% ($10 out) and 82% ($20 out), because of outlier moves. Sosnoff:
  "Don't sell zero DT premium with a half hour to go."
- **The source's own evidence:** 52 weeks, which ones not said; the underlying is not named in the text (their
  same-day work is on SPX); no dollar results, no number of trades, no costs, no entry or exit minute beyond "the
  open" and "90 minutes". The page sells brokerage accounts (tastylive is the media arm of the broker tastytrade,
  whose customers are the sellers these studies address).
- **What our records say:** (1) The last half hour. LASTHALF.md (711 sessions, 2024-02 to 2026-11): bought in the
  day's direction at 15:30, the 0.35-delta option lost 15% at the trade price and 22% at a cent a leg, and SPY moved
  13 basis points on average in those 25 minutes. That is one side, chosen by the day's move; this piece is about
  both sides sold together. If sellers of the straddle lose there, a buyer of it gains before costs: the opposite
  sign to R7's 10:00 result (the seller +$2.5 a spread at the trade price, -$2.3 at a cent a leg), and the same sign
  as the side table of item 93 that became SUNDAY_TESTS 95 (bought against the day's move: +9% at a cent a leg, read
  after the run). Neither they nor we have the two-sided trade at our costs. (2) The first 90 minutes. R7 covers a
  10:00 entry held to 15:45, not 09:30 to 11:00, so it neither confirms nor contradicts the morning claim; a 64% to
  68% win rate without the average says little, since SELLSIDE's seller also won most days and lost the quote.
  (3) "A high win rate and a net loss because of a few moves" is our bought-option record in a mirror: few winners,
  the result living on the best two or three.
- **Verdict:** `context`. No rule moves; R7 stays written for 10:00 entries on SPY. One note for the Sunday that runs
  item 95, to be decided there with the bar written first: whether to add the two-sided buyer at 15:30 (the straddle
  nearest the money, a cent a leg and 5% a side) as a second line beside the reversed directional trade. The
  post-mortem's own question is not answered here: tastylive's profit-target work is about sold premium, and for a
  bought option our EXITS.md is still the only evidence on file, with no split by the contract's price.

### 2026-12-21 (Mon, 12:20 ET) — Savor, Wilson, "How Much Do Investors Care About Macroeconomic Risk? Evidence from Scheduled Economic Announcements" (main session)
- **Source and how read:** the authors' draft of November 2011 from Wharton's faculty pages
  (faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Draft20111128p_edited.pdf), the paper printed in the JFQA in
  2013 (vol. 48, pp. 343-375); the published version and Penn's repository copy were closed to this machine. Read as
  `paper`, in part: the abstract, the introduction, the data section and sections III.B (the main result) and III.G
  (sub-samples) in the text taken from the PDF, and the rest searched by keyword; about a sixth of 62 pages. The
  tables themselves were not read, so every number below is from the authors' prose. Queue item 6.
- **The claim:** from 1958 to 2009 the US stock market's excess return averaged 11.4 basis points on days with a
  scheduled inflation, employment or FOMC announcement and 1.1 on all other days: over 60% of the year's equity
  premium on 13% of its days. The difference is 10.3 bp (t 3.77; 11.7 against 1.3 without the 1st and 99th
  percentiles, t 4.55).
- **The source's own evidence:** 1,450 announcement days against 11,641 others: 157 CPI dates to January 1971, 467
  PPI dates after that (CPI dropped once PPI came first), 621 employment reports, 279 scheduled FOMC decisions from
  1978 (before 1994 dated the day after the meeting). Returns are daily, close to close, on the CRSP value-weighted
  index over the T-bill. By half: 8.7 bp (1958-1983) and 11.4 bp (1984-2009); higher on announcement days in 9 of 10
  five-year periods; present for each kind of announcement, they say (numbers in tables I did not read). The size
  of the surprise does not explain it: no surprise measure moves stock returns significantly in their regressions.
  What matters most for us is in one paragraph: the standard deviation is 98.6 bp on announcement days against 94.6
  on others (81.8 against 75.4 without outliers), only 4% to 6% more, with the same skew and a thinner left tail.
  Nothing on costs and nothing on trading it: the authors are academics and sell nothing; their reading is that the
  premium pays for bearing news about the economy. Nothing on the hours inside the day (daily data), and the sample
  stops in 2009, before same-day options and before the 08:30 prints were traded in size before the open.
- **What our records say:** three things. (1) Our gates skip CPI, jobs and FOMC days for the open-drive ledgers
  because of option results, not because of the index's mean: on stored real prices the SPY calls on event days were
  4 of 4 at zero and the stock calls 21 with one winner (GATES.md, SUNDAY_TESTS 92). Ten basis points a day is a
  fact about holding the index; a same-day option needs fifty to a hundred from 10:00. The paper is no reason to
  lift the skip and no reason to keep it either. (2) The paper's return is close to close, so on a CPI or jobs day
  it holds the 08:30 jump, which is in the open before any of our rules can act (R1). It cannot say what open to
  close does on those days. (3) The volatility line cuts against a habit of mine: I have treated a data day as a
  day for bigger moves, though not every time: the forecast for the Fed day (12-09) set its "under 1%" claims about
  five points under the day before's (0.62 against 0.68 for a flat open), and the one for the CPI day (12-10) did
  not lower them. 12-09 was +0.35% open to close, 12-10 was -2.0%: two days, which say nothing. On fifty years of daily returns the spread was 4% to 6% wider, which is
  next to nothing. Whether that still holds open to close since 2016 is a question our daily bars answer in a minute.
- **Verdict:** `context` for the gates (nothing moves), and one `test` candidate for the forecasts, C3 in the candidates list above: it is
  about the size claim on data days, not about a trade.

### 2026-12-22 (Tue, 12:20 ET) — Adams, Dim, Eraker, Fontaine, Ornthanalai, Vilkov, "Do S&P500 Options Increase Market Volatility? Evidence from 0DTEs" (main session)
- **Source and how read:** the paper is SSRN 5641974 and no open copy was found (two web searches, one for a
  Bank of Canada working-paper version, since two of the authors work there). Read as `secondary`: Quantpedia's write-up of 2 February 2026
  (quantpedia.com/do-sp500-0dtes-options-increase-market-volatility), which carries the abstract, several long
  paragraphs of the paper's introduction and results, and four page images that were not read. No table was seen,
  so no t-statistic and no sample dates beyond "before May 2022". Queue item 7b.
- **The claim:** same-day options calm the index rather than shake it. S&P 500 volatility is lower by 60 annualized
  basis points on days when 0DTEs are present, because market makers end up long gamma on expiry days and their
  hedging trades against the move.
- **The source's own evidence (as the write-up gives it):** identification from the weekday listing schedule: before
  May 2022 same-day SPXW options existed on some weekdays and not on others (Tuesdays and Thursdays came last), and
  the weekday difference in volatility "disappears" once every day has an expiry. Market makers' hedging need is
  about 1% before 2022 and 0DTE presence adds 0.15 points; a 1 bp rise in hedging need goes with a 4 bp fall in
  realized volatility. Most of the need comes from older, longer-dated positions reaching their last day (24 bp on
  expiry day), not from options opened that day (3 bp). Higher net gamma predicts lower volatility over the next ten
  minutes, stronger reversal of E-mini order flow and "negative momentum in high-frequency returns", and the effect
  is gone after about an hour. Nothing on costs for a trader; the hedging is profitable for the intermediary "when
  transaction costs are low". The authors are academics and central-bank staff and sell nothing. Two limits the
  write-up itself shows: the natural experiment ends in May 2022, so nothing is measured on the years with a daily
  expiry; and nothing is split by the sign of net gamma.
- **What our records say:** it bears on SUNDAY_TESTS 95 and on R7, and settles neither. (1) What I wanted from it,
  the sign of the last half hour by dealer gamma in 2023-2026, is not in the write-up: nothing by time of day, and
  no post-2022 measurement. (2) Its direction agrees with what 93 found on our own bars: after a 0.5% move by 15:30
  SPY went on to 15:55 on 46% of 348 days since 2024-02 (52%, 45%, 43% by year), a lean toward reversal, which is
  what hedging against the move would look like. Agreement in sign between a 2022 experiment on volatility and a
  2024-2026 count on direction is a description, not a test: 95's bar (the other-side option above zero without its
  best two on QQQ and on IWM, in both month types and the last 3 months) stands as written, and it is option prices
  that decide it. (3) For R7 it is one more reason the same-day option is "priced about right": if the people
  hedging are damping the move, a buyer needs a cause for direction that hedging does not undo. No number of ours
  changes.
- **Verdict:** `context`. No candidate. The time-of-day question goes to the study session as request 9.

### 2026-12-23 (Wed, 12:20 ET) — Kadan, Michaely, Moulton, "Trading in the Presence of Short-Lived Private Information: Evidence from Analyst Recommendation Changes" (main session)
- **Source and how read:** JFQA 53(4), 2018, pp. 1509-1546. The accepted version sits in Cornell's eCommons
  (ecommons.cornell.edu, record a9a7cca3), but its file answered 405 to the fetch tool and to one plain download, and
  I did not try further. Read as `abstract` (the eCommons record) and `secondary` (the Cornell Chronicle's piece of
  3 August 2016 on the working paper, news.cornell.edu/node/286371). No page of the paper was read:
  no table, no count of events, no years, and the working paper's numbers may differ from the printed ones. Queue
  item 9.
- **The claim:** some institutions trade on a recommendation change before it is public and trade the other way when
  it comes out: "buy the rumor, sell the news". The buyer on the announcement day is the liquidity for those who knew.
- **The source's own evidence (as the two texts give it):** NYSE's own records of daily buy and sell volume by type of
  trader over 11 years: individuals, market makers, and institutions split into program, proprietary and agency
  trades. About four days before an upgrade the proprietary and agency buying rises sharply; on the announcement
  day the proprietary traders sell a significant part of it, while the agency traders hold on. The other side
  before the announcement is program trading ("a nearly mirror image"), not individuals: uninformed institutions
  are the ones supplying liquidity. Buying before and selling on the announcement day (the reverse for downgrades)
  averaged 1.71%, given as 106.9% a year; that is gross and belongs to those who traded before the news. Nothing
  on costs and nothing on a trader who learns of the change when everyone does. The authors are academics and sell
  nothing; they name leakage, or a bank telling its best clients first, as possible sources and say neither was
  illegal in the sample years.
- **What our records say:** it is the other half of R4. We measured the public side on minute bars: an upgrade's
  +0.61% from the open is all in the first two minutes, +0.04% from 09:32 (219 events), and the calls lose a fifth
  at every gap size (259 events, GAPLINE_WIDE.md, last Sunday). This paper says who is selling in those minutes:
  the people who bought four days earlier. That is a reason, not a new number, and it agrees in sign with every
  option result we have on rating changes. It gives nothing to trade: the 1.71% needs the information before day 0.
  Today is one more case in each direction and proves nothing: the morning's sniper, AMZN on a target raise, was
  under its open by 10:00 and did not trigger; AVGO, upgraded by a small house and left out, was +2.9% from its
  open at midday with the rest of chips.
- **Verdict:** `context`. No candidate. R4 and S2 stand as written; the sniper stays a shadow record. The paper's
  day-0 dating and its returns after day 0 are request 10.

### 2026-12-24 (Thu, 12:15 ET) — Thorp, "The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market" (main session)
- **Source and how read:** Edward O. Thorp; presented at the 10th International Conference on Gambling and Risk
  Taking (Montreal, 1997), printed in Finding the Edge (2000) and, with corrections of 2005, as chapter 9 of the
  Handbook of Asset and Liability Management, vol. 1 (Zenios and Ziemba, 2006), pp. 385-428. Read as `paper`, in
  part, from the handbook chapter's PDF (gwern.net/doc/statistics/decision/2006-thorp.pdf; the page at Occidental
  College that hosts the 1998 version answered 503 twice): sections 1, 2, 3.2, 4, 7.1 to 7.3, 9 and 10. Not read:
  3.1 and 3.3 to 3.5, blackjack, sports betting, the case study and the appendices. Queue item 10.
- **The claim:** for a bet that wins b for each unit staked with probability p and loses the stake with probability
  q, the stake that makes capital grow fastest is the fraction f* = (bp - q)/b of current capital, and the growth
  per bet is g(f) = p log(1 + bf) + q log(1 - f). More than f* grows more slowly, not faster; past a second point
  fc, growth is negative and the capital goes to zero even though every bet has a positive expectation. In the
  even-money example p = 0.53: f* = 6% and fc is about 12%. In the continuous case f* = m/s^2 (mean over variance)
  and the growth at c times f* is c(2 - c) of the best: half of f* keeps three quarters of the growth, twice f*
  keeps none.
- **The source's own evidence:** proofs and worked examples; no market data set. The author's own record is given
  without audit: a partnership he managed compounded at about 20% a year for 28.5 years with a standard deviation
  of about 6%, over what he estimates as one and a quarter million bets. He ran a hedge fund and sells nothing in
  the text. Three points in his words matter for us. (1) The estimate of the edge is more likely too high than too
  low ("systems that worked may be partly or entirely based on data mining"): if the true edge is half the estimate
  and one bets the estimated f*, growth is zero; at 1.5 times it, "we will be ruined"; so bet between half of f*
  and f*. (2) At f*, the chance of ever falling to a fraction x of the starting capital is about x: a fall to half
  happens half the time, with the right stake. (3) The theory assumes capital can be divided as finely as one
  likes; with a minimum bet "ruin in the standard sense is always possible", negligible only "if the minimum bet
  allowed is small relative to the gambler's initial capital", and in a large fall "bettors will generally either
  quit or be eliminated by a minimum bet size requirement". The long run is long: an edge of 1.1% against 1.0%
  takes two million bets to show at one standard deviation.
- **What our records say:** our minimum bet is one contract, and it is a quarter to a half of a ledger, the opposite
  of point (3). The fraction that maximises the average log growth on our stored trades (the sets of STAKE.md, each
  rule's live exit, every trade whether a $500 ledger could afford it or not; computed this noon, not a Sunday
  test):
  spy_open_drive and its put twin at a cent a leg (60 trades, mean +20%, standard deviation 131%, 37% of trades
  lose 90% or more): f* = 13.7%, zero growth at 28%; without its best three trades the mean is +3% and f* is 2.6%.
  The median contract costs $126: 25% of a full $500 ledger, close to the zero-growth point, and more than half
  of the $238 the call ledger holds now. One contract at f* needs a ledger of about $920, at half of f* about
  $1,840. The same rule at 10% a side (mean -6%): f* = 0. stock_open_drive at 10% a side (116 trades, mean +4%,
  standard deviation 207%, 53% lose 90% or more): f* = 0.9%, four dollars on $500, and nothing without the best
  three. nvda_gapdown_put at 10% a side over all 131 stored signals (mean -5%): f* = 0.
  So on the best reading we have, the live rule (one contract for up to half the ledger) stakes about twice the
  growth-optimal fraction at the start and more as the ledger falls, and on the other readings there is no edge to
  stake. That is what STAKE.md found from the other side on 12-13 (no stake rule kept a $500 ledger above water),
  and it is what the ledgers did: $238, $211 and $310 after 2, 6 and 6 real trades. It also says what a dying
  ledger does not tell us: with a positive edge and this stake a ledger still goes to its floor, so "the ledger
  fell" is evidence about the stake as much as about the rule. Each ledger variant is still judged on its trades
  (the leaderboard and the per-trade tables), which is how the reviews already read them.
- **Verdict:** `test` (candidate C4 below). Nothing changes now: the stake rule stays as STAKE.md left it, and the
  numbers above come from 60 to 131 stored trades whose means are near zero or below it without their best
  three.

### 2026-12-28 (Mon, 12:15 ET) — Londono, Samadi, "The Price of Macroeconomic Uncertainty: Evidence from Daily Options" (main session)
- **Source and how read:** Federal Reserve Board, International Finance Discussion Papers 1376, June 2023
  (federalreserve.gov/econres/ifdp/files/ifdp1376.pdf). The fetch tool could not read the file's text; the saved
  copy was turned into text and read as `paper`: the whole main text (20 pages) and tables 1 to 4, table 5 in part.
  The appendix tables (A1 to A17) and the three figures were not read. Queue item 11, the first of its two papers:
  this is the one the other Claude gave by number, and the series is now known.
- **The claim:** S&P 500 options whose life holds a CPI, jobs, GDP or FOMC release cost more than the neighbouring
  expiries that end just before it. The extra is largest for FOMC, and it grew from 2022.
- **The source's own evidence:** January 2017 to May 2023, OptionMetrics quotes on the index options, 1,119
  expirations, and only options with 7 to 21 calendar days left: shorter ones are left out on purpose, because
  implied volatility is "inaccurate at these horizons". 75 CPI releases, 51 FOMC decisions, 26 advance GDP, 74
  payrolls. Holding the release date fixed, the at-the-money implied volatility of the expiry that spans the
  release is above the control's by 1.34 points for FOMC (t 6.08), 0.89 for payrolls (t 3.81), 0.71 for CPI
  (t 4.40) and 0.44 for GDP (t 2.16), on an average level of 20.5: 2.5% to 7.5% more. The far put gains on the far
  call as well (the 10-delta put's implied volatility minus the call's: +0.23 to +0.58 points), and implied
  variance minus trailing realized variance is 0.20 to 0.63 points higher (for FOMC 44% above the control's).
  Volume is higher in the spanning expiries for CPI, payrolls and GDP, not for FOMC. The extra rose "substantially
  starting in 2022 without a commensurate increase in market volatility": for CPI the premium the options imply
  went from 0.54% a year (May 2017) to 12.2% (12 January 2023). Of 27 other releases most are not priced (ADP,
  jobless claims, ISM and the Markit PMI marginally). What it does not have: no return to buying or to selling any
  of these options, no costs (mid-quotes after filters), nothing on same-day options, and no comparison with what
  the index then did on the release day. Its variance premium sets implied variance against the variance of the
  days before, which do not hold the release, so a release day that simply moves more would read as a premium.
  The authors are economists at the Federal Reserve Board and sell nothing.
- **What our records say:** (1) The number the other Claude passed on is right, and it is narrower than the
  queue's line had it: 1.34 points is for an option one to three weeks from expiry whose life holds the FOMC day,
  not for an option that expires on the day. On an option with two weeks left it is about 7% more premium; what
  the same release adds to a same-day option the paper does not say. (2) Our open-drive ledgers skip CPI, jobs and
  FOMC days on our own counts: on stored real prices the SPY calls on event days were 4 of 4 at zero, the puts 5
  at -40%, the stock calls 21 with one winner (GATES.md, SUNDAY_TESTS 92). The paper gives a reason that agrees in
  sign (a buyer pays more for those days) and no number for our contracts. The skip stands where it stood, on 4, 5
  and 21 trades. (3) R7 says SPY's same-day options are priced about right at 10:00 over 705 sessions;
  SELLSIDE.md took every session and did not set data days apart. If a seller has an edge anywhere, the paper
  points at the days whose options are dearest; if the day is bigger by as much as the option is dearer, there is
  none. Savor and Wilson (12-21) had the day only 4% to 6% wider on fifty years of daily returns; the other
  Claude's count since 2024 has a close-to-close move over 1% on 41% of jobs days, 31% of CPI days and 29% of FOMC
  days against 19% of the rest, which holds the 08:30 jump. Neither source, and nothing of ours, measures the
  price and the move on the same options. (4) Today is no case for it: no release in the config, and the 08:30
  trade number did not move SPY.
- **Verdict:** `context` for the rules: R7 and the event-day skip stand as written. The `test` part goes to the
  candidates as a second half of C3, not as a new candidate: the price of a data day's same-day option beside the
  size of the day.

### 2026-12-29 (Tue, 12:13 ET) — Knox, Londono, Samadi, Vissing-Jorgensen, "Equity Premium Events" (main session)
- **Source and how read:** the draft of June 2025 (authors at the Federal Reserve Board), from the NBER conference
  site (conference.nber.org/conf_papers/f218782/f218782.pdf); the fetch tool could not read the file's text and the
  saved copy was turned into text. Read as `paper`, in part: the abstract, the introduction, the data section,
  sections IV.A and IV.B.1 (macro releases, by options and by nearly a century of returns) and the conclusion,
  about a third of 60 pages. The tables and figures themselves were not read: every number below is from the
  authors' prose. Queue item 11, its second paper; the other Claude had given the title and three numbers.
- **The claim:** the extra return the option market prices for an FOMC, jobs or CPI day is there and is tiny, far
  under what average returns on those days have suggested; part of the old estimates was good news after the
  fact.
- **The source's own evidence:** end-of-day quotes on S&P 500 weekly and daily expirations, October 2016 to
  December 2023, 1,319 forward periods of one or two days, options with at least a week left in the main tests
  (same-day ones are kept out on purpose: in early 2020 options under a week grew dearer with no release near, and
  retail trading sits within 48 hours of expiry). The 39 days priced highest against their neighbours hold 13 FOMC
  meetings, 9 CPI and 7 jobs releases and the elections. By options the extra for an FOMC day is 0.65 to 1.76 basis
  points, depending on the measure; days with one of the three releases are 17% of the periods and 23% of the
  priced premium. By realized returns the same days look far bigger: +25 bp per FOMC day since 1996, +21.66 in
  Savor and Wilson's 1958-2009 sample (jobs +7.36, CPI/PPI +4.59, the last not significant), +34 in Lucca and
  Moench's. On dates collected by hand back to 1928 the FOMC number is +11.84 bp (6.85 and 9.55 in the years
  outside the published samples; the prose does not say which is which, and the other Claude's table puts 6.9 on
  2010-2024), jobs +7.16 (7.47 before and 5.16 after), inflation days nothing material. And the
  part that matters for method: over 27 years of daily returns and 50 kinds of release, four show +15 bp or more
  a release and several -15 or less (pending home sales among the first, wholesale inventories among the second),
  and after the adjustment for having tested 50 none is significant; the best is FOMC at p = 0.21. The other
  Claude's three numbers for 1958-2009 are the paper's, and so are its 2010-2024 numbers for FOMC (6.9) and jobs
  (5.2); its CPI number for those years (-10.4) I did not find in the prose. Nothing on costs and nothing to trade: the authors are
  Federal Reserve economists and sell nothing; they keep a free page of the coming month's priced days.
- **What our records say:** (1) Direction on a data day: one to two basis points priced, seven to twelve realized
  over a century, against the fifty to a hundred a same-day option needs from 10:00. No reason to lean a data
  day's direction claim up, and none to trade it; the event-day skip rests on our own option counts (GATES.md), as
  before. (2) The method line is the one for us. Fifty release types on 27 years gave several 'effects' of 15 bp
  that the adjustment removed. We have run about a hundred test items on under three years of option prices, each
  with its own bar, in both month types and without the best trades, and with no adjustment for the number tried;
  the other Claude counted 3,334 versions on its side and found none above a tried-once line. Our bars already
  failed almost everything, which is the same answer from another side. What it adds for the verdict of 01-31:
  when a variant is reported as meeting line A1 or A2, the report says beside it how many variants and filters
  were tried on the same prices. That is a line in the report, not a change to the lines of SUNDAY_TESTS 98. (3)
  Savor and Wilson (12-21) is where the 11 bp came from; this paper says half of the FOMC part did not hold
  outside their years. The entry of 12-21 stands with that note.
- **Verdict:** `context`. No candidate. The queue's readable items are used up, so three were added (12 to 14),
  each on what a small buyer of short-dated options pays or on which days are priced; items 5 and 8 still wait for
  the study session.

### 2026-12-30 (Wed, 12:13 ET) — Bryzgalova, Pavlova, Sikorskaya, "Retail Trading in Options and the Rise of the Big Three Wholesalers" (main session)
- **Source and how read:** Journal of Finance 78(6), 2023, pp. 3465-3514, open access, from London Business
  School's repository (lbsresearch.london.edu/id/eprint/2827/); the fetch tool could not read the file's text and
  the saved copy was turned into text. Read as `paper`, in part: the abstract and the introduction (the first
  five of fifty pages). Sections, tables and the internet appendix not read: every number below is from the
  introduction's prose. Queue item 13. Item 12 came first in the queue and no open copy was found for it.
- **The claim:** most option volume in the United States is now retail; half of retail trades are in options
  with under a week to run, bought through wholesalers who pay the broker for the orders; these traders lose
  money, and most of what they lose is the spread.
- **The source's own evidence:** transaction-level reports from November 2019 to June 2021, with a flag for
  trades done in price-improvement auctions as the mark of a retail order. Retail is put at 62% of all option
  volume; brokers took $2.4 billion in payment for option orders in 2021 against $1.3 billion for stock orders,
  nearly 90% of it from three firms. Of retail trades, 50% are in options under a week from expiry, with an
  average quoted bid-ask spread of 12.6%; 69% of volume is calls; 72% of trades are at the money and 23%
  slightly out of it, where the quoted spread averages 29%; 42% of trades are of $250 or less, with a quoted
  spread of 23.5%; the leverage inside a weekly option often passes 50. Held ten days, the whole retail book
  lost $2.1 billion over the period; the distance between trade prices and mid-quotes adds up to $6.4 billion,
  against about $0.9 billion of commissions. The losses sit in short-term contracts, and by direction there are
  two kinds of retail trader: those who buy short-term options and lose, and those who sell them and "make
  significant profits, even after transaction costs". A third of first-time investors in 2020 had under $500 in
  the account. The years are the meme-stock years; the contracts are mostly on single stocks; nothing is said
  on same-day index options. The authors are academics and report no conflicts; the data came from Nasdaq.
- **What our records say:** (1) The paper describes our seat: a $500 ledger buying one weekly contract of $100
  to $180 is the "micro" trade with a 23.5% quoted spread. Our own fills on single-stock weeklies were 3% to 20%
  from the nearest print (FILLS.md) and the studies charge 10% a side: half of 12.6% to 29% is 6% to 15% a
  side, so the bracket's top is about right for at-the-money contracts and kind to the far ones, which the
  ledgers stopped buying on 11-09. (2) Our record has the same sign as the buyers': 43 real trades, 13 winners,
  and 160 shadow trades averaging -20% with the spread paid in full. (3) The line that is new is the sellers'.
  R7 says the seller has no edge on SPY's same-day options once a cent a leg is paid, at 10:00, with a wing;
  it does not cover single-stock weeklies, where the buyer overpays most. Whether the other side of our own
  losing single-stock signals makes anything after its own costs is a question our stored prices can answer;
  what speaks against it is in the candidate's last sentence.
- **Verdict:** `context` for the rules and the cost bracket, which stand. One `test` candidate, C5 in the list
  above. It waits for a Sunday and competes with C1 and C2 for the studies that line B2 of the verdict leaves
  room for.

### 2026-12-31 (Thu, 12:16 ET) — Londono, Samadi, "Which Days Matter for Global Equity Markets? Using Options to Price Events in the Global Calendar", and the authors' page (main session)
- **Source and how read:** FEDS Notes, 3 October 2025
  (federalreserve.gov/econres/notes/feds-notes/which-days-matter-for-global-equity-markets-using-options-to-price-events-in-the-global-calendar-20251003.html).
  Read through the fetch tool, which returned the two tables in full and the body in close paraphrase (it would not
  quote long passages): `secondary` for the prose, the tables' numbers as given. The figure's values are on neither
  the page nor its accessible-data page. Then the page the queue named, pricingthecalendar.com: it draws its table
  by script and the fetch tool saw nothing, so it was opened once in this machine's own browser and read as
  `screen` (one table, as of the 12-30 close), with its three-page method note in full as text. Queue item 14.
- **The claim:** from options that expire on neighbouring days one can read, ahead of time, what the market charges
  for each coming day. The days it charges for are inflation releases, the jobs report, rate decisions and
  elections, and not output releases.
- **The source's own evidence:** S&P 500 and Euro Stoxx 50 options with daily expirations, September 2023 to July
  2025 (the authors call the sample short); April and May 2025 are left out as noise after the tariff
  announcements. The measure is a forward lower bound on the expected return over one day, from the prices of
  out-of-the-money puts and calls on the expirations either side of it, averaged over the week before the event.
  Table 1 for the United States (1,716 forward periods; basis points annualized, t-statistic): the jobs report 53
  (8.8), the Fed's decision 49 (4.7), CPI 45 (10.4), the euro area's CPI 18 (2.8); GDP 4 (0.5); the euro area's
  rate decision 5 (1.5), its jobs and output releases nothing. For the Euro Stoxx: the Fed 39, US jobs 35, the euro
  area's own CPI 31 and rate decision 28, US CPI 24. Elections carry the largest premiums (the French first round
  of July 2024 at the 99th percentile for the Euro Stoxx and unremarkable for the S&P). The note's text and its
  table disagree in two places (the text gives 53 to the Fed's decision and reverses the two policy-rate numbers
  in the euro block), and its two pages disagree on whether foreign rate decisions are priced; the table is what
  is quoted here. Nothing on costs or on trading it: a measurement, not a rule. The authors are Federal Reserve
  Board economists. The website is Samadi's own, says it is not affiliated with the Board and sells nothing ("for
  personal entertainment and non-commercial informational purposes").
- **The page, as of the 12-30 close:** one row for each of the next eighteen sessions: the forward price of the day
  (SVIX, basis points a day) and its distance from a curve fitted through the month (abnormal SVIX), highlighted
  when above the 80th percentile of the history since September 2022. Ordinary days read 0.72 to 1.09.
  Highlighted: 12-31 itself (0.87, abnormal +0.18); 01-08 with the jobs report (1.18, +0.30); 01-13 with CPI (1.21,
  +0.25); 01-19, the first session after a three-day weekend, no event listed (1.33, +0.15); 01-27 with the Fed's
  decision (1.36, +0.38, the darkest). The days with ISM, the minutes, PPI and retail sales carry nothing (0.00 to
  -0.10). Read as a variance, 0.87 basis points a day is a standard deviation of about 0.93% and 1.36 about 1.17%
  (my arithmetic, not the page's; it is a price, so it holds a premium over what is realized on average).
- **What our records say:** (1) The three kinds of day our calendar holds and the open-drive ledgers skip (CPI, the
  jobs report, the Fed's decision; config/macro_events.json) are the three the option market charges for, and the
  ones we do not hold (GDP, PPI, retail sales, ISM, the minutes, jobless claims) are the ones it does not. The
  calendar is drawn where the price is. (2) Today: at Wednesday's close, before the Times report on Iran, the page
  already had 12-31 above the 80th percentile. My evening file put a move under 1% at 0.74 for a flat open, above
  the arithmetic's 0.69, leaning on ten quiet year-ends; the option market's price for the day reads about 0.72 on
  the same arithmetic (close to close; the claim is open to close). At noon SPY was 1.0% under its open. One day,
  and the page was not read last night. (3) Knox et al. (12-29) put the extra return priced for a Fed day at 0.65
  to 1.76 basis points; the page's +0.38 for 01-27 is another measure and the same order: fractions of a basis
  point to under two.
- **Verdict:** `context`, and a source for C3 rather than a new candidate. From tonight the evening forecast can
  carry the next session's row beside its `vol_model` line (an addition to the record, neither a claim nor a
  rule), and the week and month forecasts name the highlighted days. Whether that number beats the arithmetic on
  the size of the day is C3's question and needs the 40 scored days the Forecasts section already asks for.
