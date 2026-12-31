# Weekly test list

The Sunday review works through this list on **real option prices** (Alpaca option bars,
zoh/realopt.py / realopt2.py helpers), costs 10% of the option price (5% as a bracket; on SPY and QQQ
same-day contracts also a cent a leg, since 10% a side is several times what their quote costs: SELLSIDE.md).
Lead with the last 3 months; 2026 and the full period are context. A rule that is positive
recently but negative over two years is a candidate; the reverse is a reject.
After each run, move the item to "Done" with the headline numbers, and record the result
in EVOLUTION.md.

## Open (added 2026-10-07)

1. ~~**Champion pick when several stocks gap down.**~~ DONE 2026-10-11, see below. Same rebound rule, but choose among the
   qualifying stocks by (a) list order (today's behaviour), (b) largest gap, (c) theme that
   is heating up (1-week return of its basket), (d) smallest gap. 2026-10-07: list order
   picked AMD (-94%), the largest gap was MU (1070C $0.30 -> peak $19.45).
2. **Macro-fear open, mega cap reclaims VWAP.** Days when SPY gaps down and TLT is down
   (yields up) pre-market; AAPL/AMZN/MSFT/GOOGL/META/NVDA/TSLA that dip after the open and
   then close a minute back above VWAP (or the open) before 12:00 -> buy the same-day call
   ~0.1-0.2 delta. Control: the same trigger on ordinary days. 2026-10-07: AMZN 257.5C
   $0.10 at 09:45, $2.16 at 15:10.
3. **Pre-market gap already in the price.** (2026-10-18, live so far: 3 directional calls, open->close 2 of 3 right, close->close 3 of 3; too few to judge, keep counting.) When the pre-market bias direction matches the
   gap (e.g. 2026-10-07 put on a gap down), does the 0DTE option bought after the open still
   pay? Compare open-to-close vs close-to-close direction hit rates for claude_bias.
4. **Afternoon butterflies, only on quiet afternoons.** SPY 0DTE call/put butterfly at 14:00,
   centered, $1/$2/$5 wide, held to the close (value at expiry) and sold at 15:50. Filter:
   VIX below its 20-day average, no scheduled event left after 14:00, SPY range since 12:00
   below its median. The other Claude found unfiltered 14:00 centered $5 flies about -10%
   (sold 15:50) and +1-2% (held to close). 2026-10-07: centered $1 fly 2.7x.
5. **Far, cheap directional butterflies** (cost <= 25% of the width), centered 0.3-0.6% away
   from spot in the direction of the day, at 12:00 and 14:00.
6. ~~**Analyst rule, strict headlines.**~~ PARTLY DONE (strict filter applied to the existing realopt2 rows; zoh/analyst.py itself not yet changed). Rerun zoh/analyst.py + realopt2 with only
   "<firm> Upgrades|Downgrades <stock> to <rating>" headlines (the loose regex let 5 false
   events in, including TSLA 2026-05-11 +415%), plus a price-target-raise >= 20% bucket.
9. **Delta floor for expensive underlyings.** With a small budget, rebound_scanner on MU
   (~$1,000) could only afford a 3.3%-OTM same-day call (Alpaca delta 0.00, target 0.08);
   it expired worthless. Test skipping (or switching to the cheapest affordable strike with
   delta >= half the target) when the best affordable delta is below 0.03.
10. **Rotation laggard, no news.** Mega-cap platform in a heating theme, down >= 5% from its
   20-day high, gapping +1% to +2.5% pre-market on a day the AI-hardware basket is red
   pre-market: buy at the open or after a +1% confirmation. One example so far
   (META 2026-10-12); count how often it happens and what the option made.
11. **Hot theme into its industry event.** Optical (LITE/CIEN), the hottest theme for a
   month (+18-34% 1m), fell ~10% on the first day of the OCP summit with no news
   (sell the news). Check past event days (OCP, Computex, GTC, Hot Chips) for the hottest
   basket's open-to-close and the 0DTE put.

14. **Pre-earnings drift with 2-4 week calls (compounder phase).** Buy ~0.3-delta calls
   expiring after the report, 10 trading days before it, sell the day before the report.
   RUNUP.md (stock only): +1.6% median excess, 60% up; +11.4% for names already running >5%.
   Real option prices, last 3 months first, with and without the best trade. Also test the
   0DTE version: the sniper's open buy on names 5-10 days before their report vs other days.

16. **Bearish macro days: SPY puts and put snipers.** (Partly answered by MACRO_SURPRISE.md: with 2019-12+ data a hot print does not make the afternoon follow through on SPY/QQQ; the put-sniper half is still open.) Days with a hot CPI/PPI/jobs print (or
   yields up >= 5bp and futures red by 09:00): buy a 0DTE SPY put at 09:35 and, separately, a
   ~0.1-delta put on the weakest mega cap in a cooling theme. Real option prices, last 3
   months first, with and without the best one/two trades, against all other days. Live so
   far: 10-07 put day -97% (afternoon auction reversal), 10-14 SPY put +52% at 10:01.

17. **Vertical spreads vs single legs (prep for the compounder phase at $2,000).** Same
   sniper days and the 0DTE SPY bias days: buy ~0.3 delta / sell ~0.1 delta vs the single
   ~0.1-0.3 delta leg, real option prices, last 3 months first, with and without the best
   trade. Then the 2-4 week version around hyperscaler capex and pre-earnings windows
   (AVGO/NVDA/AMD/MU into GOOGL/MSFT/META/AMZN reports). The account has options level 3
   (diagnostics 2026-10-13), so spreads are allowed. Expectation: spreads cut the fat tails
   this phase lives on, so they belong to `compounder`, not `zero-or-hero`.

20. **Follow-the-open with split exits (owner approved 2026-10-16).** (2026-10-18: added as spy_open_drive and stock_open_drive with half at 3x and the rest held to 15:45; each has its own ledger. Open until they have live trades.) zoh/research/opendrive.py now
   compares take3 / hold / trail / half3_hold / half3_trail on the same entries (the 3x cap cut
   the tails: 2026-10-16 SPY 766P $0.18 -> $3.56). If a split exit is positive over the last 3
   months without the best two trades, add a shadow "SPY 10:00 follow-the-open" variant.
   Result (EVOLUTION 10-16 evening, REGIME.md): only calls hold up. Use move size as the gate,
   not trend or VIX (no label known in advance picked the good periods; uptrend + calm calls
   were among the worst). Candidates: SPY calls >= 0.5% above the open at 10:00, half at 3x,
   rest to 15:30 (n=17, +30% / +4% / -19%); TSLA/NVDA calls >= 0.8% (+21% / +10% / +2% all,
   +57-65% in 2026). Never puts. Each gets its own $500 ledger under item 19.
   Gates from REGIME.md section 5: skip macro release days, monthly options-expiry week and
   Fridays; each ledger goes shadow-only after 5 straight losses, live again after a shadow win.

24. **Dip-buy with 30-60 day calls, live shadow log (owner idea 2026-10-21).** DIPS.md: positive
   in the last 3 months only (call, +50%/-50% exit: +22% / +18% / +14%, n=26, 3% costs), negative
   over the last year (-8%, n=117), and random entries did as well over 2.7 years. Debit spreads
   were worse than single calls; at 10% costs everything loses. Track the daily signals and their
   real option outcomes for a month before building a bot variant (needs multi-day holding and
   $500-2,500 a contract, more than the main ledger).
   Started 2026-10-26: zoh/research/dipwatch.py runs after each Trade afternoon job and writes
   journal/dipwatch.csv (signal, contract, close; outcomes filled 20 sessions later). Review the
   rows on 2026-11-29.

26. **Open-to-10:00 move under 0.1% vs Fridays (the other Claude's question, 2026-10-23).** Split
   leader_follow, megacap_reclaim and the catalyst picks by the SPY open-to-10:00 bucket and by
   weekday on real option prices.
30. **Sell the news by theme state (2026-10-29, OPPORTUNITY_TESTS.md).** Gap-ups >= 2% in a cooling
    sector: last 3 months 113 events, -0.72% open to close, 37% up (heating +0.62%, 54%). Price it with
    0.2-delta puts on real option bars: does -0.7% pay the spread and theta? Split earnings vs
    non-earnings gaps (the daily test mixes them).
31. **Rotation laggard and financing fade (owner, 2026-10-29).** Laggard after a group shock: 32
    events +0.40% (no edge without the best trade); chip-selloff days -> internet laggard: 3 months
    8 events +1.29%, 75% up. Better laggard choice (exclude names that reported in the last 5 days;
    10-29 would have picked NFLX, not META). Financing fade: list mega-cap debt/equity raise dates
    from the Alpaca news feed (2 years), open->close and +5 days vs SPY, split "with a FCF plan"
    (ORCL 10-28 +10%) vs without (MSFT 10-29 -1.9% open to close, META offering week -12%).
32. **Buy the expectation (owner, 2026-10-29).** RUNUP.md: +1.6% vs SPY in the 10 days before a
    report, reaction day -1.6%. Options version: buy a ~0.3-delta call expiring after the report 8-10
    trading days before, sell the day before; real option prices for the 201 reports (IV ramps into
    the print). If positive over the last 3 months and without the best two, it replaces a weak
    variant (population is at 12).
33. **Post-earnings filter for rebound_scanner / megacap_reclaim (other Claude, 2026-10-28/29).**
    Their 1,986 reports: no bounce edge after a move beyond the implied one. Our 5 live rebound
    shadows were not earnings gaps. Test the AMZN 10-30 case and the 2-year scanner backtest with and
    without skip_after_report_days 3 before changing the champion.
36. **Go with the day's driver, generalized (2026-11-01).** DONE 11-08 (GAPDOWN.md, zoh/research/gapdown.py): the
    nvda_gapdown_put rule (gap down, still 0.1% under the open at 10:00, the put the $500 ledger can buy nearest 0.40
    delta, take3) on ten mega caps since 2024-02, same-day-expiry days, costs 10% each way, last 3 months / last year /
    since 2024-02 (n, avg / without the best / without the best two): NVDA 9 +112% / +91% / +73%, 26 +22% / +12% / +3%,
    43 +28% / +22% / +16% -- the only name positive at every horizon. AVGO 11 +54% / +36% / +16%, 30 +17% / +10% / +2%,
    49 -7% / -12% / -17% (candidate at most: positive recently, negative over two years). AMD 10 +34% / +10% / -20%,
    then -8% over two years; MU -34% / -1% / +1%; TSLA -57% / -25% / -18%; META +3% / -14% / -15%; AMZN +9% / -17% /
    +1%; GOOGL +24% / -21% / -3%; MSFT -25% / -18% / -21%; AAPL +20% / -35% / -31%. Pooled 412 same-day trades: -7% over
    two years, +19% / +15% / +12% in the last 3 months (77). "The biggest gap-down of the group" (one a day, 141 same-day
    trades): -19% / -21% / -23% over two years, -17% in the last 3 months -- rejected; picking the biggest gap picks MU,
    TSLA and AMD, the names where the rule loses. Without a budget (0.40 delta regardless of price) the picture is the
    same. So the edge is NVDA's, not the rule's; no second gap-down ledger, AVGO goes on the watch list for a re-run
    in a month.
33b. **Post-earnings day one (2026-11-01, partial).** Live: megacap_reclaim bought AMZN 245C on 10-30
    (day one after its report, -$56) and the intraday AMZN put lost -$198 the same day; rebound_scanner
    picked NVDA, not the post-report gaps. A report calendar for 2 years is still missing, so the
    scanner backtest with/without skip_after_report_days is not done. The owner was asked (10-30/31)
    whether to keep day-one names out of the sniper and intraday picks; no answer yet.

37. **Intraday picks far from the open, and a stop on same-day picks (2026-11-02).** AMZN 11-02
    was picked at +4.0% from its open on a pre-market upgrade and went 0.43 -> 0.61 -> 0.01 while the
    stock gave back 2.5%; leader_follow (buy the strongest after +1.5%) is -16% over 3 months without
    its best trade. On minute bars for every pick and opportunity since 10-01, and the scanner
    universe for 3 months: entry->close by distance from the open at entry (< 1%, 1-3%, >= 3%) and by
    catalyst timing (in session vs pre-market); then on real option prices, the live exit vs a -50%
    stop vs "sell if the stock loses half its move since the pick". Last 3 months first, without the
    best one and two.
38. **Put sniper on a "none" day for a fresh negative of the stock's own (2026-11-02).** Tested the
    same night on real option prices (journal/research/FADES.md, zoh/research/fades.py; 100 events in
    two years over 61 large caps: 44 equity offerings, 46 debt offerings, 10 acquirers). Equity
    offerings gap down (11 of the last 12, -2% average) and the day from 10:00 is a coin flip: last 3
    months 12 events, the stock fell after 10:00 in 4, the 0.25-delta put with the live exit rule
    -39% (-45% without the best); entered at the 09:31 close with the below-open gate, 6 events,
    -21% / -37% / -51%; two years 14 gated events +2% / -16% / -25%. Offerings >= $5B (ORCL 02-04,
    INTC 08-10/11, META 10-26/27, NBIS, MSTR): 7 events, put -34%, 1 win. Debt offerings: puts -30%
    to -36% in every period. Stock-financed acquirers: the classifier found 2 (AMD/World Labs 09-29
    +58%, RKLB/Iridium 0%); cash acquirers 8, mixed (NFLX/WBD +173%, GOOGL/Wiz -60%). Verdict:
    rejected as a real-money rule; today's ORCL (+3.0% after 10:00) and MRVL (+7.0%) are the tail,
    the median offering day drifts about 1% after the open. Stays an opportunity type. Open: the
    acquirer sample (needs headlines that carry size and stock component; score them live), and a
    size x theme filter (mega-cap AI capex raises in a cooling theme) once there are 20 of them.

39. **Day-two cross-sectional reversal (other Claude's question, 2026-11-03).** They measured a -0.60
    rank correlation between 11-02 and 11-03 returns across 100 stocks (below the 1st percentile since
    2010; long-run mean -0.01, and the day after a high-dispersion day reverses only 51% of the time).
    Today fit it: ORCL -8.9% then +5.8%, WDC/STX/SNDK sold hardest then +3-5% at the open, XLP/WMT/COST
    gave back the week's rotation; MRVL (own fresh negative) was the exception. Not measured here. Test
    on our 61-name daily file: rank correlation day t vs t+1 by month, conditional on dispersion deciles
    and on the theme state (cooling vs heating), last 3 months first, then 2 years; what matters for us
    is whether 'yesterday's worst mega cap in a cooling theme' has an open-to-close edge on day two
    (the 11-03 ORCL/memory bounce) and whether that beats the gap-up fade of item 30. Prior: no.

40. **Failed bounce in a cooling theme, the put mirror (2026-11-03, BOUNCE.md, zoh/research/bounce.py).**
    Two years of real option prices: 14 days where SMH was down >= 10% over the prior month and gapped up
    >= 1%; 6 of them (43%) were back below the open at 11:00 and had a chip below its own open outside a
    report window. The 11:03 0.20-delta put on that weakest chip: live exit +28% per $1 (33% win), -7%
    without the best, -53% without the best two; half at 3x then hold +43% / +11% / -31%; pure hold +11%
    / -27% / -72%; a stock stop (sell when the stock reclaims its open) adds nothing. The SMH put is
    similar (+45% / -1% / -35% live). Two trades carry it (AVGO 2025-04-08 +205%, MRVL 2026-11-02 +178%),
    one is a disaster (MU 2025-04-09, the tariff-pause day, -93%), three small losers. Held bounces
    (above the open at 11:00) closed higher 7 of 8 times, +1.4% open to close. Verdict: candidate at most;
    stays a checklist item for the intraday check (the 2026-11-03 put mirror), not a mechanical rule;
    re-run when the sample reaches 15 failed days. Note the rule picks the weakest chip, which on 11-02
    was MRVL (not MU): its put did +178% live.

41. **Two-month call verticals, the owner's parameters (2026-11-04, VERTICALS.md, zoh/research/verticals.py).** First pass:
   `dip` (20 sessions after a turning fire) +10% on debit over two years (127, 56% win, +7% without the best two), `fire` -1%,
   `heat` -7%, control -3%; chips dip +17% (27). Next: hold 45 and 60 sessions instead of 30 (57 of 127 dips left on the time
   stop), dip at 10 / 30 sessions after the fire, split entries with an earnings date inside the window from those without,
   ETF spreads with $5-wide strikes only, and the put-vertical mirror on `heat` (the trend entry lost in every window).
42. **The 11:30 check-in (2026-11-04).** DONE 11-08, stock only (MIDDAY.md, zoh/research/midday.py, 30-minute bars
   2024-02 to 2026-11-05): SMH above its open at 10:00 and below it at 11:00 or 11:30 happened on 84 days (2.6 a month,
   13 in the last 3 months). SMH 11:30 -> close +0.26% average, 63% up; the weakest cached chip (NVDA/AMD/MU/AVGO) below
   its own open at 11:30: +0.28%, 59% up; chips already <= -2% at 11:30: 48% up, median -0.20%; last 3 months the weakest
   chip 11:30 -> close 36% up (11 days, median -0.20%). What the 13:16 check sees from 13:30 is the same (+0.18%). So the
   mirror arming between the check-ins is not a put signal on average; 11-02 (MU -3.4%) and 11-04 were the tail. The
   11:21 check-in stays as a judgment check (owner), no mechanical rule; the option leg of the failed-bounce put is in
   BOUNCE.md (-7% without the best). The 1-minute option replay (0.20-delta put from 11:33) was not run.
43. **Theme-state filter, forward test (2026-11-04, THEMES.md).** From 11-05 every sniper and intraday pick carries the
   theme state at entry in its file; after 20 trades compare call results in heating / neutral / turning with the
   backtest's 57% / 34% / 21%. Also the rebound_scanner retirement watch: the variant has 12 trades (42% win, -14% avg,
   real -$196), the family 20 (rebound_scanner_wide 6, _any 2); the gate is per variant, so it retires at 20.
44. **Ops: two Trade runs overlapped 15:32-15:48 on 11-04** -- CLOSED 11-08: they did not. The job timestamps show the
   queued run starting only after the dispatched run ended (11-04 run 70 jobs 20:48:50Z after run 68 ended 20:48:48Z;
   11-05 run 72 20:45:29Z after run 71; 11-06 run 76 20:45:49Z after run 74), each exiting within a minute because the day
   was done. The "overlap" came from reading run created_at as the start. The two cron runs arrive 6-7 hours late most
   days (14:40-15:30 ET) and queue behind the 08:30 dispatch, which is why the dispatch exists; no lease needed. Side
   finding: the Dashboard workflow's GitHub Pages deploy failed 4 times this week ("Deployment failed, try again later",
   GitHub side) and the next push healed it.
45. **The lock gate (2026-11-05).** Owner: "这是可预测的". Definition registered before the replay: at 10:00 ET
    LOCK = SPY below its open AND VIXY up >= 3% from its own open AND >= 8 of 10 mega caps (AAPL, MSFT, NVDA, AMZN,
    META, GOOGL, TSLA, AVGO, AMD, MU) below their opens. Replay since 2024-02 on 30-minute bars: how many lock days,
    SPY / QQQ / SMH 10:00-to-close on lock vs other below-open days, and the OPENDRIVE put rows (SPY/QQQ/NVDA/TSLA,
    take3 / hold / trail) split by the gate. Also test the weaker gates one at a time (VIXY alone, breadth alone) and
    the macro-day overlap. If lock days are few or half of them close up, "predictable" was hindsight and it is
    written down as such. If the gate holds: a shadow variant that buys the SPY put (and, with a turning theme and a
    sector negative, the weakest chip's put) at 10:00 on none days when locked. Result (11-05 evening, LOCKGATE.md): 694 sessions, 11 lock days, today the 11th. The other ten: SPY +0.1% avg from 10:00 to the close, 36% closed below the 10:00 price, six bounced; SPY 0DTE puts on lock days 20% win, -58% take3 / -88% hold (10), QQQ -83%. Breadth >= 8/10 alone (92 days) leans down (62%, -0.1%) but SPY puts still -26%; NVDA/TSLA puts on breadth days +20% last year (27, +4% w/o best 2, -19% last 3 months) are a candidate at most. VIXY >= 5% at 10:00: n=1 (today). Verdict: hindsight; no shadow variant. Next: extend the index-only replay to 2020-2023 (the 2022 lock days) and test the magnitude gate (VIXY >= 5%, SPY <= -1%). DONE 11-08 (LOCKGATE_2020_2023.md, `--start 2020-01-02 --end 2024-01-31 --suffix 2020_2023`): 1027 sessions, 15 lock days (26 with 2024-26). SPY 10:00 -> close on them +1.4% average, median +0.5%, only 4 of 15 (27%) closed below the 10:00 price; lock and SPY <= -1% at 10:00: 4 days, +2.9% (2022-01-24 +2.5%, 01-28 +3.1%, 05-06 +1.2%); VIXY >= 5% alone: 3 days, +4.7%. Breadth >= 8/10 alone: 163 days, 48% down, +0.1%. The macro column is empty there because the release calendar starts in 2024. Verdict unchanged and harder: lock days are mostly reversal days; 11-05 was one of the few that kept falling. Item closed.
46. **Tue/Thu blindness of the universe gap variants (2026-11-05).** DONE 11-08 (GAPDOWN.md, zoh/research/gapdown.py):
   the nvda_gapdown_put rule replayed since 2024-02 with the nearest expiry, the ledger's contract (one contract <= $150,
   |delta| >= 0.06, nearest 0.40), take3 exit, costs 10% each way. Mon/Wed/Fri same-day: last 3 months 9 trades 67% win
   +112% / +91% / +73% (median +208%), last year 26 trades +22% / +12% / +3%, since 2024-02 43 trades +28% / +22% / +16%.
   Tue/Thu with the next expiry (1-2 DTE): last 3 months 7 trades 43% +39% / +12% / -26% (median -45%), last year 28
   trades -19% / -27% / -36%, since 2024-02 56 trades -22% / -27% / -31%. The 11-05 187.5P (+183%) is the best of the
   seven. Verdict: the blindness protects the ledger; no `nvda_gapdown_put_near`, no any_expiry on the real variant.
   rebound_scanner on Tue/Thu was not re-run (EXITS.md already has rebound_tt negative).
47. **Overnight dip-buy (owner, 2026-11-05 talk).** DONE 11-08, stock only (DIPBUY.md, zoh/research/dipbuy.py, 30-minute
   bars): 16 days since 2024-02 with SPY >= 1.5% down open to close (11-05 has no next day in the data yet). Bought at the
   close: SPY to the next open -0.08% average (69% up, median +0.18%), QQQ 0.00%, the day's weakest ETF (SMH on 14 of 16)
   +0.47% (56% up); to the next 10:00 about zero; to the next close SPY +0.93% (62%), QQQ +1.21% (69%), weakest +1.92%
   (75%). Next-day CPI/NFP/FOMC (3 days): -0.3% to -1.2%. All-days base rate +0.06% to the open. Verdict: the overnight leg
   alone has no edge worth a rule; the bounce, when it comes, is the next session (OVERNIGHT.md, day-after-crash 54%
   up). Stays an opportunity type, no shadow variant.
48. **The 3% line on liquidation days (2026-11-05).** PARTIAL 11-08 (MIDDAY.md): only two days since 2024-02 had SMH
   <= -3% from its open at 10:00 in the 30-minute data (2025-02-27, 2026-06-25); chips beyond 3% below their open at
   10:00: 7 legs, 57% up, +0.21% to the close (the 06-25 bounce +2 to +7% vs the 02-27 slide -3 to -5%). Too few to
   judge. The 11-05 line stays a checklist note (measure from the 10:00 price on a liquidation day), no mechanical
   change; re-run with 1-minute bars when there are 10 such days.
49. **Pooled "sell at k x vs hold" table (2026-11-05 evening exchange).** DONE 11-08 on our side (SELLK.md,
   zoh/research/sellk.py): 79 real and shadow contracts since 10-19 with a 15:45 price. Per $1: the recorded live exits
   -14% / -19% / -23%, hold to 15:45 -22% / -29% / -36%, sell all at 2x -28%, at 3x -29%, half at 3x then hold -25%; 47%
   of trades reached 1.5x, 33% 2x, 18% 3x, 5% 5x. Among the 26 that reached 2x: recorded +118%, hold +98%, sell 3x +75%,
   half 3x + hold +87%; among the 14 that reached 3x: hold +212%, recorded +185%, half 5x + hold +196%. Puts (11): hold
   +166% vs recorded +81% vs sell 3x +42%; calls (68): hold -52% vs recorded -30%. So a fixed k x take is worse than the
   trail we run, and holding only pays on the put side (small n, the ORCL 10-30 put at 6.3x). The other Claude's rows with
   both legs (9, appendix) agree: the k leg 2.9x, the held or trailed leg 5.1x average, 2.7x median, 4 of 9 above 3x,
   all conditional on winners (757P 17.4x). Their machine-readable two columns had not arrived by Sunday morning.
50. **Structure layer for the check-ins (owner, 2026-11-06, from the EvaPanda alert at 12:18: "SPY lower high on the 5-min,
    will chop into the close; chips weak, NVDA near its low").** What the alert does that we do not: it fires on a structural
    change, not on a clock, and it names levels (day high 742, a mid level 738.2, prior close 733). Quick replay on the cached
    30-minute bars (2024-02 to 2026-11-05, 693 sessions), SPY from 12:00 to the close: up >0.3% at 10:00 and faded >0.3% by
    12:00 while still above the open: n=8, 100% closed above the 12:00 price, +1.75% avg; 12:00 at least 0.4% below the
    morning high and above the open ("lower high"): n=25, 60% up, +0.52%; up at 10:00 and below the open by 12:00: n=11,
    36% up, -0.23%; day after a >=2.5% SPY drop: n=8, 38% up, -0.18%; all days 52% / 0.00%. So a noon lower high is not a
    bearish signal on its own (if anything the opposite, small n); losing the open by noon is. To build: (a) a `structure`
    block in every intraday file: open, prior close, day high/low, VWAP, 10:00 and 12:00 prices, higher-high / lower-high
    state for SPY, QQQ, SMH and the pick; (b) an event-driven Discord notice (no orders) from the bot when SPY or SMH loses
    its open, takes out the day's low/high, or makes a lower high after 11:00; (c) replay with 1-minute bars: VWAP cross and
    lower-high after 11:00 as a put-mirror confirmation vs the current "below its open at 11:21" rule.
51. **Real orders at the ask do not fill on illiquid same-day contracts (2026-11-06).** DONE 11-08: spread gate live
   (PR #108: (ask-bid)/ask > 0.5 -> shadow at the mid, no real order). Replay of the broker's orders since 10-19: 30 buy
   orders, 25 filled (83%); fills 2.0% below the limit (= the shadow ask) at the median, 3.6% on average, 8 of 25 at the
   ask; the five cancels were all limit-at-ask on thin quotes (ORCL 0.24 10-23, AMAT 1.32 10-28, LLY 0.91, GE 0.54 x2).
   Exits: real minus shadow median $0.00 a contract (mean -$0.04). One shadow exit was a stale quote: TSLA 392.5C on
   11-04 booked 1.14 at 15:45 while the real market sell filled at 0.01 (the stock closed 8 points under the strike) --
   item 54.
52. **catalyst_open strike rule on high-priced stocks (2026-11-06).** DONE 11-08: delta floor 0.06 live (PR #108).
   Replay (STRIKEBUDGET.md, zoh/research/strikebudget.py): the 27 picks since 10-01 at their live entry minute under four
   strike rules with the real stake (20% of the main ledger). `old` (nearest the target among affordable): 26 taken, 5 of
   them under 0.06 delta, per $1 -30% / -38% / -47%, ledger dollars -$856. `floor`: 21 taken, 6 skipped, -29% / -39% /
   -49%, -$703. `pct` (strike within 2% of the spot): 11 taken, -34% / -54% / -68%, -$442 (rejected: it mostly skips).
   `nobudget` (the target delta, no stake): -21% / -33% / -41%, so the small stake costs about 9 points per $1 by forcing
   strikes. The floor saves ~$150 of 27 picks and nothing else: the catalyst family is negative under every rule
   (snipers 14 picks live rule -13% / -35% / -52%; intraday 13 picks -30% / -46% / -51%).
53. **prev_close feed and the overnight carry (2026-11-06).** DONE 11-08, first half: bot.previous_close used IEX daily
   bars, which end on IEX's last print. SPY IEX vs SIP close since 08-01: mean 0.010%, max 0.059% (11-05, 733.43 vs
   733.00); NVDA mean 0.031%, max 0.103%. Now SIP with the request ending at today's midnight (free history), IEX as the
   fallback (PR). Second half not done: the overnight gap distribution of carried catalyst contracts (how often the stock
   gaps against a carried pick by more than the option is worth).
54. **Shadow exits at stale quotes (2026-11-08, from item 51).** TSLA 392.5C 11-04: shadow 'time' exit booked at 1.14 while
   the real market sell filled at 0.01 with the stock 8 points under the strike; the shadow stock_open_drive row shows
   +58% against a real -99%. The spread gate (PR #108) books wide entries at the mid; exits still take the last quote.
   Replay exits.csv 'time' rows against the contract's 15:45 minute-bar close (sellk.json has both) and, if the shadow is
   systematically high, book the shadow exit at the bid (or the mid when the spread is over 50%).

55. **Entry retry slack on a fast tape (2026-11-09).** PARTLY DONE 11-09 evening (owner: 按你的来): index
   contracts (SPY/QQQ/IWM) retry up to +50%, single stocks keep 10% (bot.retry_slack, PR #111); the
   replay below is still open. spy_open_drive's real SPY 753C: limit 0.37 at the ask unfilled
   for 90 s, fresh ask 0.51 (+38%) beyond ENTRY_RETRY_SLACK 10% -> no retry, $0 real, while the shadow at 0.37 made
   +280% (half at 4.0x, trail 1.405). The 10% slack was set for illiquid single-stock contracts whose fresh ask is a
   stale quote; on SPY (spread 3%, 566K volume) the fresh ask is real. Replay every unfilled real entry since 10-01 (the
   bot logs 'no retry, fresh ask X vs Y') with a retry capped at +25% / +50% / uncapped, and every filled entry with a
   hypothetical +25% worse fill, by family (SPY/QQQ open-drive vs single-stock catalyst). Proposal if it pays: slack
   by family (index 0DTE 0.5, single stock 0.1), owner's call because it raises the entry price of real orders.
   11-15: not replayed. The index slack (50%) has been live since 11-09 and no real index entry has gone unfilled since;
   the bot's 'no retry' log lines are in the Actions logs, not in the repo, so the replay needs them saved first. Left open,
   low priority: the three real buys of the week filled 2-8% below the first ask.
56. **The turning-theme filter's cost on catalyst days (2026-11-09).** AMD +7.4% open to close (+13.3% day) on an
   Oppenheimer upgrade and the NVDA-alternative trade, AVGO +4.6%, MU +4.3%: all in the turning chip theme, all
   un-pickable by the rule (28 calls on turning names won 21%, -68% avg). Split those 28 by cause: own catalyst (upgrade,
   contract, product) vs bounce-buying without news vs sector sympathy. If the own-catalyst subset is not negative, the
   filter should exempt it (keep blocking bounces and sympathy). Also list every turning-theme catalyst day since 10-01
   with the 0.2-delta same-day call result, so the filter's cost has a number next to its benefit.
   11-15: not split by hand yet. The class table of item 57 covers the same ground from the other side: a rating change
   is the catalyst class that pays in any theme state (13 snipers, 10 right, +0.91%), and three of this week's were on
   names the map had as cooling (AAPL 11-11, AMD 11-12). The exemption of 11-09 stays; the 28-trade split is left open.
57. **Sniper by catalyst class (2026-11-09).** DONE 11-15 (WEEK46.md). WMT call on two target raises (JPM $145 06:33, UBS $149 11:04): +0.9% open
   to close, all of it after 14:00; the 131C 0.24 -> 0.19 carried. 10-16 and 11-02 were the same class (target raise /
   small-broker upgrade) and also went nowhere by the check-in. Table every pre-market sniper since 10-01 by class
   (major-broker upgrade, target raise only, product/trial/contract, priced offering, other) with stock open to close,
   the live option result and the hero result. If 'target raise only' is negative on >= 8 samples, the checklist demotes
   it: a target raise alone goes to `opportunities`, the sniper needs an upgrade, a product or a contract.
   RESULT 11-15 (18 snipers with a live entry of 24; real option minute bars, 10% costs; avg / without the best / without
   the best two). At the stock, open to close its way: rating changes (upgrade or target) 13 picks, 10 right, +0.91%;
   company news 10 picks, 5 right, -0.46%. Target raises alone: 6 picks, 5 right, +0.70%, so the pre-written bar ('target
   raise only negative on 8 or more') is not met and the class is not demoted. The class that loses is company news:
   0.10 delta live rule -61% / -82% / -98% (7 entries, 14% win), 0.45 delta -63% / -74% / -87%. Rating changes: 0.10 delta
   +24% / -3% / -24% (10 entries, 50% win), 0.45 delta with half out at 2x +17% / +7% / -4% (60% win), carried +22% / +12% /
   +6%. DECISION: every sniper carries `class`; when both exist the rating change is named; a company-news sniper is
   named at 0.25 or lower; new shadow rating_open (rating changes only, two contracts nearest 0.45 delta, half at 2x,
   trail from 1.5x). Not a ban: catalyst_open keeps trading every class, so the split is measured live. Ten entries are a
   candidate. Out of sample, every strict upgrade / downgrade headline of two years on 25 large caps (95 events, bought
   09:32 when the stock is not against the rating, nearest expiry): upgrades, 62 events, 0.45 delta with half at 2x:
   sold day one -9% / -14% / -17%, carried to expiry with the trail on +19% / +12% / +5% (52% win); 0.30 delta carried
   +25% / +17% / +9%; the last 3 months, 10 upgrades, 0.45 delta carried +12% / -9% / -17%. Downgrades, 33 events: -16% to
   -40% at both strikes, carried or not. So the base rate agrees with the ten picks only when the contract is carried
   (rating_open carries, as every catalyst variant does), and the recent quarter is one trade from negative.
58. **Put-mirror live sample ledger (2026-11-10).** The 11:00 confirmation gave its first clean loss: SMH lost its 479.00 open at
   11:5x (not armed at 10:16 or 11:21), MU the name; untradable (the day's one catalyst entry went to AMZN at 10:18) and scored
   as a sample: MU 714.56 at 11:21 / 707.10 at 13:17 -> 725.11 close (+1.5% / +2.5% against the put, best for the put +2.1% at
   the 12:4x low 699.63), SMH closed +1.1% above its open. Live armings so far: 11-02 win (MU 860P 1.51 -> 27 live exit, +1315%
   held), 11-04 unjudged (MU -3.4% at the close, no 11:21 check yet), 11-05 not re-armed (SMH -5.8% from open but the 11:00
   bounce), 11-06 flat (MU put pick 689.69 -> 690.00, best +2.0%), 11-10 loss. Put every arming (date, arm time, SMH vs open at
   11:21 / 13:17 / close, name, name's move from 11:21 and 13:17 to the close, 0.2-delta put result) in one table and keep it
   current; the rule stays as is until the table has 10 rows. Item 40's BOUNCE.md numbers (arming between the check-ins is not a
   put signal on average) already say the tail carries it.
   11-13, row 6: armed from the open (SMH never above its 499.93 open; the morning file had called the week's chip bounce 'a
   bounce inside a downtrend'), SMH -3.9% from its open at 10:17, -4.9% at 11:22, -3.75% at 13:17, -2.64% at the close. No name
   inside the 3% line at any check (AMD -6.0% / -7.6%, NVDA -5.5% / -6.5%, AVGO -3.6% / -4.9%, MU -2.3% at 10:17 then -3.8%), so
   no pick. AMD as the name: 532.51 at 10:17 -> 534.06 close (+0.3% against the put, best -2.3% at the 520.01 low of 11:50); from
   11:22, 523.77 -> 534.06 (+2.0% against). MU from 10:17 (764.43, the one name inside the line then): +1.8% against; from 11:22
   +3.4% against. Scored as: armed early, nothing left in it by the check-ins. Six rows: 1 win, 1 loss, 1 flat, 3 not traded.
   11-15: six rows, unchanged; the rule stays until ten.
59. **The pick extension line by the name's own range (2026-11-10).** DONE 11-15 (WEEK46.md). AMZN 11-02 (picked +4.0% from its open -> 255C -98%) and
   AMZN 11-10 (picked +2.0% from its open on a 06:38 catalyst plus a 09:55 piece -> 277.5C -64% at the close, topped 272.88 within
   minutes) both topped right after the pick. The 3% line was set on chips (AMD/MU days of 5-7%); a platform name's normal day is
   ~2%, so +2.0% on AMZN is already an extended move. Test on the 13 intraday picks plus the 10:16 / 11:21 / 13:16 opportunity rows
   with an entry-time price: extension from the open divided by the name's 20-day average open-to-high range (Alpaca daily bars),
   result from the pick to the close and the 0.2-delta option result, bucketed at < 0.5x, 0.5-1.0x, > 1.0x. If the > 1.0x bucket
   is the losing one, the line becomes 'one average range' instead of a flat 3%; until then it is an item, not a rule.

   11-13, the put side of the line: the names already 3.6-6.0% below their opens at 10:17 gave almost nothing more by the close
   (AMD +0.3%, AVGO +0.9%, SMH +1.3%, NVDA +1.4%, TSLA +0.4%: all against the put), and from 11:22 they bounced harder (AMD
   +2.0%, MU +3.4%, SMH +2.4%, CRWV +4.9%). Five put samples from 10:17 and none right at the official close. The other side
   of the same day: META, the no-news leader at +0.6% from its open at 10:17, closed +2.3% (+1.7% from the check), a call the
   'relative strength is not a catalyst' rule passed on. Add them to the table with their own-range multiples.
   RESULT 11-15 (17 intraday picks, entry-minute prices). Thirteen of the 17 were already one average range or more from
   the open (their way) at the pick: from the pick -0.38%, the 0.2-delta option -15%; the four under one range -0.35% and
   -74%. The own-range line does not separate anything: nearly every pick is past it. What separates is the clock and
   the flat distance. Under 2% its way: 5 picks, 3 right from the pick, +0.10%, option +13% / -27% / -36%; 2-3%: 7 picks,
   3 right, -0.07%, option -48%, no winner; 3% or more: 5 picks, 0 right, -1.26%, -42%. Before 11:00: 7 picks, 4 right,
   +0.11%, option +4%; after 13:00: 8 picks, 1 right, -0.62%, option -40% / -46% / -52%. All 17: right open to close on 16
   (+2.01%), right from the pick on 6 (-0.37%), one went 1% further. The opportunity log agrees: listed by 10:00, 101
   ideas, 37% paid, +0.25% against SPY; 10:01-12:00, 62 ideas, 21%, -0.18%; after 12:00, 16 ideas, 6%, -0.31%.
   DECISION (the week's one filter change): no pick at the 13:16 check-in from 11-16; it lists what it would have picked
   as an opportunity with conviction `yes`, and the pick returns when 10 of those hold 4 or more that went 1% further.
   The 3% line stays as it is (the 2-3% bucket is 7 picks).
60. **A trail for the open-drive family (2026-11-11).** DONE 11-15 (WEEK46.md). First live trade under the 0.35-delta ledger rule: stock_open_drive TSLA
   392.5C 1.69 at 10:01 -> 3.73 at 10:56 (+121%, TSLA 395.43) -> 0.09 at the 15:45 market sell (-$160, the ledger $493 -> $333);
   11-04 the same variant's TSLA 392.5C went 3.3x -> 0.01 and 11-09 spy_open_drive's 753C sold half at 4x and trailed the rest
   (+280%, the shadow's only big win). The family has half_at 3.0 and no trail (spy_open_drive_put trails after 2x). SELLK.md
   pooled: hold (-22%) is worse than the recorded exits (-14%) over 79 contracts, and among the 26 that reached 2x hold (+98%)
   beats sell-at-2x (+80%) and half-at-2x-hold (+89%): the pooled table does not say 'sell earlier'. Replay the open-drive
   contracts only (SPY/QQQ and NVDA/TSLA since 10-19, exits.csv peaks plus minute bars) with trail 40% after 1.5x, after 2x,
   half at 2x + trail, and hold, by family; if a trail beats hold on these 0.35-delta contracts without the best trade, set
   trail_after on spy_open_drive and stock_open_drive (a ledger decision, Claude's under the 11-09 mandate; one day is not
   evidence, hence the item).
   11-12 addendum, the hero arm as the 'hold' control: the catalyst legs with a trail and their heroes on the same contract are
   a live A/B. Four matched pairs so far (trail leg vs hero): 11-06 GE 330C -98% / -98%, 11-10 AMZN 277.5C -100% / -100%, 11-11
   AAPL 357.5C -4% / -100%, 11-11 MSFT 515P +10% / -100%: trail -48% avg, hero -100%. Unmatched heroes (different strike) tell
   the same story this week: TSM 415C 1.01 -> 7.13 peak -> 1.40 at the 11-12 close, AMD 617.5C 1.65 -> 4.17 -> 1.66, AVGO 377.5C
   1.49 -> 2.80 -> 1.01, while the trail legs took +56%, (none affordable), +12%. Keep the heroes as they are (they are the
   control, not a strategy) and count the pairs on Sunday with the per-$1 table.
   11-12 evening, from opendrive.json (real 0DTE prices, 10% costs, ~0.7% out of the money, data to 2026-10-15), the live-like
   trades by exit. NVDA/TSLA calls at +0.8% (89 trades; 53% reached 2x, 31% 3x): hold +27% (+4% without the best two), trail
   (arms at 2x, out at 60% of the peak) +19% (-2%), half at 3x + trail +15% (+1%), all out at 3x +3% (-2%). SPY calls at +0.5%
   (19): all out at 3x +68% (+28%), half at 3x + trail +65% (+25%), hold +30% (-31%). SPY puts at -0.5% (27): -28% to -38%
   under every exit. So the backtest does not support a trail or a 3x take on stock_open_drive: hold is its best arm, and one
   contract with half_at 3.0 and no single_take is already a hold; the 11-04 and 11-11 TSLA round trips are the price of the
   tail. On spy_open_drive the 3x take (single_take) is right. Left for Sunday: the same table on 0.35-delta strikes and
   through 11-12, next to the hero-vs-trail pairs (single-stock catalyst contracts 1-4% out of the money are a different
   animal from 0.4%-OTM open-drive contracts).

   11-13, the week's heroes at expiry: all six ended at zero (TSLA 415C, WMT 131C, LLY 1470C, TSM 415C after a 7.1x peak, AMD
   617.5C after 2.5x, AVGO 377.5C after 1.9x). Hero record: 11 trades, 0 wins, -100% each (catalyst_open_hero 6,
   catalyst_intraday_hero 5); four of the eleven traded at 1.25x or better first. The trail legs on the same picks: catalyst_open
   17 trades 41% win -11%, catalyst_intraday 13 trades 54% win -4%. Sunday: the per-$1 table, and whether the heroes have
   answered what they were set up to answer (the bar for retiring is 20 live shadow trades; they have 11).
   RESULT 11-15, on the 0.35-delta strike and the ledgers' own days (opengate.json to 11-12). NVDA / TSLA calls: all 29
   trades hold +69% / +39% / +12%, trail from 2x +31% / +8% / -5%, all out at 3x +16% / +8% / 0%, half at 3x + trail +36% /
   +18% / +2%; the last 3 months, 12 trades, are negative under every exit (hold -31%, take3 -13%, trail -20%, half3 +
   trail -18%; without the best -36% to -46%). SPY calls, 16 trades: all out at 3x +64% / +51% / +38% against hold +69% /
   +37% / +11%. SPY puts, 17: trail +21% / +1% / -18% against hold +39% / -5% / -28%. DECISION: no change. The exit is
   not what is wrong with stock_open_drive: nothing beats hold over the full sample and nothing is positive in the last
   three months. With the SMH gate open the last 3 months are 7 trades, 43% win, +3% / -20% / -42% (gate shut: 5 trades,
   -78%); the 11-11 loss (-95%, gate open) is not in the replay's rows and takes the seven to about -9%. The ledger is at
   one win and four losses in a row; the fifth pauses it. The heroes: 11 trades, 0 wins, -$4,110; six traded at 1.5x or
   better first (TSM 7.06x, AMD 2.53x, AVGO 1.88x, MSFT 1.84x, LLY 1.64x, AAPL 1.54x); with the small leg's trail the same
   stakes come to about -$508 (from the recorded peaks). On real prices the hero rule (0.10 delta held to expiry) is 18
   snipers, 0 wins, -95%. Holding to expiry is what turns them to zero, not the size. They stay as they are until 20
   trades (the bar), 6 and 5 now.
61. **Were the drops traceable? (owner, 2026-11-13 talk: "these drops all had signs you could follow").** DONE 11-12 evening
   (owner: "do not wait for Sunday, compute it now"; journal/research/DROPS.md, zoh/research/drops.py), result at the end. Test the claim both
   ways, not only on the days that fell. (a) Events: every day since 2024-02 with SPY <= -1.5% close to close or SMH <= -4%, and
   for 2026-10-01 onward by hand: 10-30, 11-02, 11-05 (theme drops) and 11-09, 11-12 (NVDA event gaps). (b) Lights on the evening
   before, each computable from data we already have: chips `turning` in THEMES (fired 10-13), SMH >= 12% below its 20-day
   closing high with SPY down < 1.5% over five days (the other Claude's condition, chosen after 11-05), AI-chain breadth
   (share of the 16 names below their 20-day average), 10Y change over five days, and for the recent weeks a hand count of
   financing / target-cut headlines on the chain (Melius 11-02, ORCL $20B, the AMZN supplier loan) and of company-specific
   negatives on NVDA (from 11-08). (c) The base rate that decides it: on ALL evenings with the same lights on, how often a drop
   followed within 1, 3 and 5 sessions; report hit rate, false-alarm rate and the lift over the unconditional rate, without the
   best-known episode (2026-11-05) as well. THEMES already says `turning` alone is a coin flip for the theme (87 episodes: 34
   continued, 25 recovered, 28 neither). (d) Split by kind: theme drops vs single-name event gaps; for event gaps measure the
   gap against the open-to-close move (11-09 NVDA -7% gap then +3.2% from the open; 11-12 -13% gap then +10.0%), i.e. whether
   'seeing it coming' could have been traded after the open at all. Use: if a combination of lights shows a lift >= 2x on >= 20
   lit evenings, it becomes a sizing input for the ledgers on lit evenings (a ledger decision under the 11-09 mandate), not a
   short signal; if not, it stays what it is today, a filter on what we do not buy.
   RESULT (2020-01-02 to 2026-11-12, 1,726 evenings; the last two years 502). (a) Recall on the recent leg is perfect: turning,
   diverge and breadth were lit before 10-14, 10-16, 10-22, 10-30 and 11-05, stretched before 10-22 and 11-05; the same lights
   were lit on every evening from 10-13 to 11-10, the up days included (11-09 +2.4%, 11-11 +1.3%). (b) Base rate, last two
   years: turning is lit on 14% of evenings and a -1.5% SPY day follows within five sessions 29% of the time against 23% on any
   evening (1.3x; SMH -4% days 1.9x); breadth lit 26%, 37% vs 23% (1.6x); rates 1.6x (1.3x since 2020, 0.7x in 2026); diverge 0.4x
   (SPY near its high is the calm regime). 12 of 29 drops (48 of 125 since 2020) had no light at all. Per episode: 2 of 12
   turning runs had a drop within five sessions of the first lit evening, 4 within ten. (c) `stretched` clears the bar written
   above: 2.4x on 22 lit evenings in two years, 2.2x on 64 since 2020, 2.3x on 54 before the known episode; 9 of 15 runs had a
   -1.5% day within five sessions. But +1.5% days are 2.0-2.2x as frequent too, the next session averages -0.06% and SPY five
   sessions later was up in 7 of the 15 runs: a volatility state, not a direction. The bar was badly written (it did not ask
   for asymmetry) and the backtest has only 4 live-like trades on stretched evenings, so no sizing change follows from it; the
   light is recorded in the morning file as a big-day light. (d) Event gaps: mega-cap gaps <= -5%, 131 in two years, open ->
   close +0.31%, 52% above the open; NVDA gaps <= -3%, 16, +1.73%, 56%; SPY gaps <= -0.7%, 46, +0.11%, 54%: nothing to short
   after 09:30. (e) The lights against opendrive.json (135 live-like trades to 2026-10-05): calls after a breadth evening 34
   trades, 59% win, +57% take3 (+42% without the best two) against 74 trades, 31%, -5% (-15%) after other evenings; lit beats
   unlit in each period slice; it is NVDA/TSLA (22 trades, 59%, +58% vs 67 trades, 28%, -15%), not SPY (12 vs 7, no
   difference). Six lights, two sides and four exits were looked at, so this cell is a candidate, not a rule: item 62.

62. **Chip breadth as a gate for stock_open_drive calls, and the put side (2026-11-12, from DROPS.md).** DONE 11-12, 23:50 ET
   (owner: "62 too, do not wait for Sunday"; journal/research/OPENGATE.md, zoh/research/opengate.py), result at the end. After an evening with
   >= 75% of the chip names below their own 20-day average, NVDA/TSLA calls at +0.8% from the open at 10:00 won 59% (+58% take3,
   +41% without the best two; 22 trades) against 28% (-15%; 67 trades) after other evenings, and lit beat unlit in the last 3
   months, the last year and before. Against it: the cell was found among 6 lights x 2 sides x 4 exits; the data ends 2026-10-15;
   and the live ledger's trades on lit evenings are 1 win (10-19 TSLA +259%) and 3 losses (11-04, 11-09, 11-11 TSLA, two of
   which peaked at 2.2-3.3x). To do: re-run opendrive through 11-12 on 0.35-delta strikes with the light of the evening before
   in each row; test the alternatives that would make chip breadth a proxy (SMH below its 20-day average, a VIX level, SPY's own
   20-day breadth); report lit vs unlit without the best two and for the last 3 months. If it holds, breadth becomes next week's
   one filter change: stock_open_drive trades only after a lit evening. Until then the review tags each stock_open_drive trade
   lit or unlit (`python -m zoh.research.drops --today` in the morning file). Separately, SPY puts at <= -0.5% lost under every
   exit (27 trades, 22-33% win, -28% to -38%): spy_open_drive_put holds a $500 real ledger and has not traded; decide on Sunday
   whether it stays real.
   RESULT (OPENGATE.md; 168 signals 2024-02-01 to 2026-11-12 re-priced at the contract nearest 0.35 delta, and the same 10:00
   signals on the stock alone for 2020 to 2023, which the option data does not reach).
   (a) The breadth light is not the gate. On the 0.35-delta strike held to 15:30 the split is still there (lit 28 trades, 54%
   win, +56%, +17% without the best two; not lit 67 trades, 25%, +8%, -23%), but it fails the bar written before the prices
   were read: shuffling the lit days reaches the gap in the average 17.6% of the time (0.9% for the win rate, before counting
   the 48 cells it was found in); there is no dose: 75-99% of chips below their average 18 trades 67% win, all twelve 10
   trades 30%; the lit trades sit in 9 of the 12 quarters and 2026 Q3 holds 7 of their 15 wins; the six trades after
   the discovery data (10-19 to 11-09) were all lit and one won (-41%), the ledger's own five 1 win; and in 2020 to 2023 the
   stock did the same after lit and unlit evenings (+0.27% against +0.28% from 10:00 to 15:30; 154 and 419 signals).
   (b) The plainer state it stands in for does better. The light never lit with SMH above its 20-day average, and `SMH
   below its 20-day average` adds 16 trades of the same kind: 44 trades, 50% win, +74%, +38% without the best two, against
   51 trades, 20%, -23%, -56% (shuffles reach it 1.6% and 0.2% of the time, picked from 15 states after reading them). On
   the ledger's own rule (Mon/Wed, the stronger name, no macro day, no monthly-expiry week): 15 trades 67% win +189% against
   14 trades 21% -60%. Out of sample on the stock alone, 2020 to 2023: the +1% from 10:00 that the call needs came on 44%
   of such days against 35% (231 and 342 signals; 46/37, 48/34, 42/35, 42/36 by year), 33% against 27% in 2024 to 2026. The
   call made money on 30 of 38 days with that +1% and on 2 of 57 without. So: a tilt of 6 to 9 points on the win rate, a
   third of what the option sample shows. A refinement found on the way (dip above the 100-day average 67% win, below it
   24%) does not survive 2020 to 2023 (43% against 44%) and is dropped.
   (c) What the ledger rests on: 2 of 12 calendar quarters averaged above zero (2026 Q2 +163% on 15 trades, none after a lit
   evening; 2026 Q3 +102% on 18). Without them: 62 trades, 26% win, -35%, and both sides lose (SMH below 31 trades 35% win
   -7%; above 31 trades 16% -63%). stock_open_drive was given its ledger on 10-16 on its last three months of real prices,
   which were 2026 Q3.
   DECISION (ledger decision, 11-09 mandate; the one filter change for the week of 11-16): stock_open_drive places real
   orders only after an evening with SMH below its 20-day average (`real_when` in config, judged by the bot at the last
   close; unknown state = shadow only); the shadow trades every signal as before. It changes nothing this week or next:
   SMH is below its average now (501.92 against 520.72) and 11-16 to 11-20 is the monthly-expiry week, which the ledger
   skips. Come-off bar: once the shadow has 10 signals on `above` evenings, the gate is removed if they won 4 or more, or
   averaged above zero without the best one. The breadth light stays in the morning file as a volatility note only. SPY
   calls get no gate (2020-23: +0.04% below against +0.23% above).
   The put hand stays real. On its own strike, days and exit it is not `negative under every exit`: 17 trades, 47% win,
   +21% under the trail, +1% without the best, -18% without the best two (all weekdays, 27 trades: 37%, -8%, -21%, -34%).
   New and against it: in 2020 to 2023, after SPY was 0.5% or more below its open at 10:00, it bounced 1% or more by 15:30
   on 31% of days and fell 1% further on 18% (62 signals; 2024-26: 10% and 17%, 30 signals): the bounce is the commoner
   tail. No evening state helps: the SMH split flips sign between the two periods. About six signals a year, at most half
   of $500 each, paused after five losses in a row; the owner chose it on 11-05 as a tail position with these odds in view.

63. **A release pop that fades before the bell (2026-11-13).** DONE 11-15 (WEEK46.md). October PPI came in a tenth light at 08:30; SPY went from +0.39%
   to +0.71% by 08:33, was back at +0.39% at the 09:30 open, and the open was the day's high (-0.75% open to close, -1.96% at the low). The bias
   was final at 08:37 and never saw the fade. Test on every 08:30 release day since 2024-02 (CPI, PPI, NFP, claims on big
   days; SIP pre-market minutes): the 08:31-08:40 extreme against the opening print; when half or more of the pop (or drop) is
   gone by the open, how often does open-to-close run against the first reaction, against days where it held? If it has lift,
   the checklist gets a 09:20 read on release days (the bias file may be rewritten until 09:30) and p_up moves on it.
   RESULT 11-15 (the calendar only holds CPI and jobs days since 2025-10, plus the 11-13 PPI: 26 days, 25 with a first
   reaction of 0.15% or more; SIP minutes, the 08:29 print, the 08:30-08:40 extreme and the 09:30 opening print from the
   same unadjusted bars). Half or more of the reaction gone by the open: 16 days, open to close with the first reaction
   on 8, avg -0.19%, against it by 0.5% or more on 3. More than half still there: 9 days, with it on 4, avg -0.34%,
   against by 0.5% or more on 2. No lift either way: a pop that fades before the bell says nothing about open to close.
   No 09:20 read is added and p_up does not move on it; 11-13 was one day.
64. **The entry minute of the open sniper (2026-11-13).** DONE 11-15 (WEEK46.md). catalyst_open bought TSLA at 09:32:01 on the first closed bar (403.12
   against a 401.20 open: the 'not against the pick' gate passed) one minute after the day's high (404.40); 398.5 a minute
   later, -2.85% open to close. The gate reads one bar. Replay the 17 catalyst_open entries and the sniper days since 10-01 on
   minute bars: enter on the first closed bar (now), or only once the stock has held above its open for 5 closed bars, or above
   the first 5 minutes' high; compare the option entry price, the share of days entered, and the result with the same exit.
   SNIPERS_REAL.md found 09:40 and 10:00 entries no better on average; this asks about the gate, not the clock.
   RESULT 11-15, on the stock (24 sniper days, minute bars; the option leg was not replayed). Live gate (first minute
   09:32-10:00 at or beyond the open): enters 18 of 24 at +0.38% from the open, 11 right from the entry, +0.30% to the
   close. Five closed minutes in a row beyond the open: 15 of 24, at +0.98%, 10 right, +0.18%; on the 15 days both
   entered the live gate made +0.74% and the five-minute gate +0.18%, so waiting costs more than it screens. A close
   beyond the first five minutes' extreme: 11 of 24, at +0.90%, 9 right, +0.76%: fewer and better, on eleven entries.
   DECISION: the live gate stays; the breakout gate is a candidate to re-run when there are 20 entries.
65. **Friday and the put hand (2026-11-13).** SPY was 753.85 at 10:00, 0.82% below its 760.07 open, on a Friday: the put hand's
   signal with its weekday off. SPY fell to 745.20 by 11:35 and closed 754.37 (+0.07% from the 10:00 print: the put paid
   only to someone who sold into the 11:35 low). With OPENGATE.md's Friday rows (10 of the 27
   put signals fell outside the ledger's days and were mostly losers) count this one too before touching the weekday rule.
   11-15: counted, nothing changed. Item 60's put row is the reference (17 put trades on the ledger's days: trail +21% /
   +1% / -18%).
66. **The SPY call never takes a side (2026-11-14, owner: "review the week's problems").** DONE 11-15 (WEEK46.md). Since the bar went to p_up >= 0.60
   / <= 0.40 on 10-23: 16 sessions, 0 calls, 0 puts, so claude_bias and claude_confirm have had no trade in three weeks. This
   week p_up was 0.54 / 0.44 / 0.53 / 0.50 / 0.53 and SPY closed above its open on four of the five days (+1.45%, +0.26%,
   +0.40%, +0.43%, -0.75%; graded missed, ok, ok, ok, missed). Compute the calibration buckets over all sessions since 10-05
   (p_up against the share of closes above the open) and how many days a 0.57 / 0.43 bar would have called and what they did;
   if the buckets carry no information either way, say so and retire the two variants' slots instead of lowering the bar.
   RESULT 11-15: 16 mornings since the bar, p_up between 0.44 and 0.54 on every one, so no bar above 0.55 would have
   called a day (0.57 / 0.43: none). Brier 0.240 (0.250 for a flat 0.50). Buckets: 0.50-0.55, 13 mornings, 11 closed above
   the open (+0.17%); 0.45-0.50, 2 mornings, 0 above (-2.47%); under 0.45, 1 morning, above (+0.22%). The side leaned to
   was right on 10 of 13, 'always up' on 9 of the same 13. The five days that took a side (all before 10-23) were right
   open to close on 4. DECISION: the bar stays and the variant stays: the estimate is what never moves, and 16 mornings
   do not show the lean is worth more than the tape's drift. A line in CLAUDE.md step 3 says so.
67. **Put ideas in an up week (2026-11-14).** DONE 11-15 (WEEK46.md). Week of 11-09 (SPY +2.6%, SMH +4.9%): 92 ideas, 27 paid, 26 right, 39 wrong.
   Calls 54: 22 paid, 17 wrong, +0.34% against SPY. Puts 38: 5 paid, 22 wrong, -0.72% against SPY. Pre-market ideas 49: 20
   paid; after 10:00, 43: 7 paid. Listed when already 3% or more its way from the open, 18: 10 wrong. Rating changes 10: 7
   paid, 0 wrong, +1.88% against SPY. Split the whole log the same way (direction by the week's SPY sign, listed before or
   after 10:00, extension at listing) before changing a habit: one week is one tape.
   RESULT 11-15 (179 ideas, 12 sessions). By the tape: calls on days SPY closed above its open 69 ideas, 39% paid,
   +0.31% against SPY; puts on those days 54, 24%, -0.24%; calls on days it closed below 34 ideas, 3% paid, 79% wrong;
   puts on those days 22, 45% paid, +0.42%. By the clock: see item 59. By type: analyst 13 ideas, 54% paid, 1 wrong,
   +1.42% against SPY (+1.04% without the best); company_news 46, 35%, -0.04%; sector_move 22, 9%, -0.14%;
   relative_weakness 14, 14%, -0.44%; rotation_laggard 9, 11%, -0.59%. The ideas mostly follow the day: a put list in an
   up week is the post-mortem's `tide`. No habit changed on one week; the 13:16 pick (item 59) is the only change.
68. **The rotation map says last week's story (2026-11-14).** DONE 11-15 (WEEK46.md). Graded this week: wrong, half, wrong, right, wrong. It had chips
   `turning` Monday to Wednesday while SMH led (+4.9%, +1.1%, +0.5% open to close), and listed the bounce as `heating` on
   Friday morning, the day it was sold (-2.6%). The states are built from 1-week and 1-month returns, so they flip after the
   move. Score every morning's heating / cooling list since 10-05 against the same day's open-to-close by theme: if heating
   themes do not beat cooling ones the same day, the map stays as a filter on our own picks (THEMES.md, item 56) and stops
   being graded as a forecast. Also from this week: the new SMH gate on stock_open_drive (item 62) was open on both losing
   days (11-09 SMH 463.96 against a 536.94 average, 11-11 483.63 against 526.53), so it would have blocked neither loss; the
   ledger has one win and four losses in a row (+267, -150, -71, -53, -160) and a fifth pauses it.
   RESULT 11-15. My own lists, 30 mornings: heating beat cooling open to close on 12 (0 of 5 this week); against SPY the
   heating names averaged -0.07% and the cooling names -0.45% (below SPY on 20 of 30: the cooling list has some
   information, the heating list none). The theme model, next day's basket open to close less SPY's: heating 772
   theme-days -0.02%, beat SPY 50%; turning 464, +0.13%, 53%; last 3 months heating 84, -0.07%, 50%; turning 119, -0.19%,
   50%. DECISION: the map stays as context and as the filter of THEMES.md; it is not a same-day forecast and a line in
   CLAUDE.md 2b says so. The premarket_rotation grade keeps being written, as a record of the read, not as evidence.
69. **The slow drift after an upgrade, and the option that holds it (2026-11-15, owner: "think: what else could work?").**
   DONE 11-15 (SLOWDRIFT.md, zoh/research/slowdrift.py). The stock, from the open of day 0, on the 62 upgrade headlines of
   two years that were not against the rating at 09:32: +1.08% to the close of day 0 (63% up), +2.86% by day +3 (70%),
   +3.01% by day +5 (66%; +2.42% without the best two), +4.75% by day +10 (70%; +3.81% without the best two); the same 25
   stocks on every other day: +0.03%, +0.52%, +0.84%, +1.63%. The last 3 months, 9 events: +3.38% by day +5 (8 up), +5.67%
   by day +10. Downgrades do nothing the put's way (33 events: +0.37% day 0, -0.68% by day +5). So the edge is a week-long
   drift, and same-day contracts 3-5% out of the money ask it for one day's 4%.
   A call on the Friday nearest three weeks out (18-28 days), costs 5% each way, upgrades over two years (50-60 events;
   avg / without the best / without the best two): 0.60 delta bought at the first trade 09:31-10:00 and sold at the close
   of day +5: +12% / +9% / +5%; day +10: +23% / +17% / +13%. 0.45 delta: +12% / +7% / +3% and +22% / +14% / +8%; bought at the
   day-0 close: +14% / +10% / +7% and +31% / +23% / +16%. 0.30 delta: +17% / +13% / +9% and +29% / +20% / +13%. Every single-leg
   cell is positive without its best two; wins are 42-52%. By year (0.45 delta, day-0 close, day +5): 2024 +18% (11
   trades, -1% without the best), 2025 +11% (21, +2%), 2026 +14% (28, +8%). The last 3 months, 9 events, day +5: +8% to
   +21%, positive without the best two when bought at the close (+7% to +12%); day +10 is +46% to +104% on one or two
   trades (negative without the best two). At 10% costs each way day +5 is flat (+1% to +6%; -2% to -7% without the best
   two) and day +10 still +10% to +25% (+2% to +5%). The 0.60 / 0.30 debit vertical loses (-9% to +5% at 5% costs, -17% to
   -36% at 10%): two legs of costs and a capped tail. Downgrades lose in every cell (-11% to -25%).
   What it costs: one 0.45-delta contract three weeks out is $814 at the median ($495-$1,475 for the middle half; 2 of
   60 under $250), 0.30 delta $455 (14 of 60 under $250). A $500 ledger cannot hold it.
   DECISION: rating_open (nearest expiry, 0.45 delta, carried with the trail; +19% / +12% / +5% on the same events at 10%
   costs) starts on 11-16 as planned and is the first live sample of this drift. The three-week version is a candidate
   for a second shadow (`rating_slow`: an expiry at least two weeks out, one contract near 0.45 delta, sold at the close
   of day +5 or +10); it needs two things the bot does not have (an expiry floor in days and a day-count exit), so it is
   added with tests when a slot opens (leader_follow retires at its next trade). If the shadow holds, the question for
   the owner is the ledger's size, not the rule. Left to test: a put credit spread under the stock on the same events
   (the stock is 2% or more lower after five days on a quarter of them), and the same drift on the pre-earnings window
   (RUNUP.md: +1.6% median over ten days).
   OUT OF SAMPLE, 11-16 (SLOWDRIFT_WIDE.md; owner: "which factors can change?", the first one changed was the universe):
   the same events on 105 large caps outside the 25 (502 headlines, 278 upgrades). It does not hold. The stock: +0.88% from
   the open to the close of day 0 (62% up; the same stocks on other days +0.04%), then nothing: +0.97% by day +5 against
   +0.53% on any day, +0.96% by day +10 against +1.01%. Most of day 0 is over by the entry: from the 09:32 price to that
   close the stock adds +0.22% (52% up; +0.38% and 55% on the first 25 names). The three-week call, 5% costs: 0.45 delta
   bought at the day-0 close -11% / -13% / -14% sold on day +5 and -11% / -15% / -17% on day +10 (274 trades, 30-32% wins);
   0.60 delta -14% and -11%; 0.30 delta -11% and -12%; bought early -1% to -23%; every cell negative, each of the three
   years negative (-16%, -16%, -1%), and -11% on the 256 exits that had a real trade (so the intrinsic floor is not what
   sinks it). The last 3 months, 16 events: -19% to -32% on day +5. Technology names outside the 25 (86 upgrades): the stock
   -0.01% by day +5, the call -20%; everything else (188): +1.02%, -7%. Contracts a $500 ledger can hold ($250 or less):
   0.45 delta 101 trades, +0% / -4% / -9% on day +5, -12% on day +10; 0.30 delta 156 trades, -8% and -15%.
   What the first table was: zoh.analyst.SYMBOLS is the list of names we trade, chosen in 2026 because they had moved;
   a week-long drift after good news on the winners of two years is what picking winners looks like. DECISION: `rating_slow`
   is withdrawn; no ledger question goes to the owner. rating_open stays a shadow because it costs nothing and its exact
   rule has not been run on these events, but its support is now my ten picks and a biased 62: item 70.
70. **rating_open's own rule on the out-of-sample events (2026-11-16).** rating_open (nearest expiry, 0.45 delta, half out
   at 2x, trail from 1.5x, carried) was added on the 25 names' numbers (+19% / +12% / +5% carried, 62 upgrades) and on ten
   picks of mine (+17% / +7% / -4%). Item 69 found the 25 names are a biased sample for anything past day 0. Run the same
   pricing (week46.upgrades_near's rule) on journal/research/slowdrift_wide_events.json (278 upgrades, 105 names; about an
   hour on Actions, outside market hours). Bar written before the run: if the carried result is negative without the
   best two over two years, rating_open is retired at the next weekly review whatever its live trades say (it will have
   three or four); if it is positive there too, it stays and the 25 names stop being quoted as its evidence.
71. **The put mirror that is off at 11:21 and back on after noon (2026-11-16).** The 10:16 file wrote "no put if SMH is
   back above its open" and at 11:22 it was (469.15 against 467.68, after a 462.19 low); the mirror stayed off. After
   12:39 (CNBC: Nvidia's board is not considering Huang's return) SMH went back under its open and closed 461.90 (-1.45%
   open to close); the 10:19 candidate MU went 735.60 at 11:22 -> 719.02 (-2.3%), the 13:17 would-be put 723.30 -> 719.02
   (-0.6%). One day, so a test, not a rule. Question: on days the morning filed chips as cooling or turning and SMH was
   below its open by 10:30, split by where SMH is at 11:20 (below its open / back above it) and ask how often SMH closes
   below its open, and what a 0.2-delta same-day put on the weakest chip mega cap within 3% of its open makes from 11:20
   and from 12:30 to the close (real option bars, 10% costs each way; last 3 months first, without the best one and two).
   Bar, written before the run: if the "back above at 11:20" days close below the open on at least 55% and the 12:30 put
   is positive without its best two over the last 3 months, the 11:21 check-in keeps a re-arm line for 12:30 and the
   13:16 file scores it; otherwise the no-put line stays as written. Also counts toward the 13:16 comeback bar: the
   would-be pick of 11-16 (MU put, conviction yes) went 0.6% its way, not 1% (1 of 10 logged, 0 held 1%).
72. **The ideas are bets on the index (2026-11-18, owner: "think about why").** 251 scored ideas since 10-29: when SPY
   moved the idea's way over the same minutes, 76% right, 46% paid, +1.19% (127 ideas); when it moved against, 27% right,
   9% paid, -1.08% (124). Calls -0.03% on average, puts +0.21%. The 11 scored snipers were all calls: right on 6 of 6
   days SPY closed above its open (+1.51%), on 1 of 5 days it closed below (-2.11%). The 15 ideas I marked yes or maybe
   since 11-13 were 11 calls (0 right) and 4 puts (4 right) over three down sessions; the 21 controls were 13 puts. So
   "the controls beat my picks" is the direction mix on down days, and the pick itself has added nothing beyond the
   market. SPY closed below its open on 11-13, 11-16, 11-17 and is below it on 11-18, each with the high in the first
   minutes; SMH gap-ups since 10-14 closed above the open 5 of 10 (-0.46%). Questions: (a) score every idea on the stock
   minus its beta times SPY over the same minutes (60-day beta), by type and conviction: is anything left? (b) on the 62 +
   278 upgrade events of two years, does day-0 open to close depend on the market's state the evening before (SPY above or
   below its 20-day average; the prior session's open-to-close sign)? Bar, written before the run: if (a) leaves no type
   above +0.2% after beta with 20 or more ideas, the idea list goes down to the types that pass and the rest stop being
   listed; if (b) shows upgrades at or under 0% open to close in one state and +1% or more in the other with 40 or more
   events each, the sniper is named only in the good state (the shadow keeps both). No rule changes before that.
   **RUN 2026-11-22 (WEEK47.md, week47.json).** 260 of the 278 upgrades priced. The rule (0.45 delta, half out at 2x,
   trail from 1.5x), carried: -17% / -19% / -20% (average / without the best / without the best two); sold on day
   one -18% / -20% / -20%; at 5% costs -6% / -7% / -9%; last 3 months (16 events) -9% / -25% / -40%; 2024 -32%, 2025
   -27%, 2026 +6% (-2% without the best two). 0.30 delta and plain holding are no better. **Bar: retired.**
   rating_open is out of the config (population 10), T4 is off the trial shelf, and the ten picks it was added on
   are no longer quoted. My guess before the run (it fails) held.
73. **The 3% line as a "no by construction" (2026-11-18).** DONE 11-29 (WEEK48.md, LINE3.md). Intraday ideas by how far the stock had already gone the
   idea's way from its open when listed: 3% or more, 51 ideas, 47% right, 29% paid, +0.34%; 1-3%, 67, 55%, 22%, +0.18%;
   0-1%, 33, 42%, 15%, -0.41%; against or flat, 36, 50%, 25%, +0.02%. The line came from one day (11-13: six puts past it
   were wrong) and one call (AMZN 11-02); on 11-18 the UNH control (-3.5% from its open at 10:17) was -7.7% by noon. The
   log's other cut says something different: listed within 0.25% of the day's extreme, 52 ideas, 17% paid. Question: on
   real option prices (0.2 delta, nearest expiry, 10% costs each way), ideas past the 3% line split by whether they were
   at the day's extreme when listed (under 0.25%) or off it. Bar: if the past-3%-and-off-the-extreme group is positive
   without its best two and no worse than the within-3% group over the last three weeks, the conviction rule "past the
   3% line is a no" comes out of CLAUDE.md and "at the extreme" replaces it; the pick rule's own 3% line (a pre-market
   catalyst is priced) is tested separately.
   **72 run the same day (2026-11-18, stock moves, the log and daily bars only).** (a) After the market (stock move
   minus 60-day beta times SPY over the same minutes; average beta 1.9): all 251 ideas +0.04%, 51% positive. Types with
   20 or more: company_news +0.22% (63 ideas, +0.12% without the best, 56% positive), sector_move -0.48% (26, 27%
   positive), sector_intraday -0.32% (24; raw +0.78%). analyst +0.70% (19 ideas, one short of 20; +0.52% without the
   best). By what I did with them: the 219 listed but not picked -0.06% (48% positive), the 31 picks and snipers +0.65%
   (71%); the 11 snipers +1.15% (9 of 11). (b) Upgrades open to close, 340 events pooled: SPY above its 20-day average
   the evening before +0.85% (220), below +1.06% (120); after an up session +0.81% (176), after a down one +1.04% (164);
   after the market +0.82% to +0.86% in every state. The bar for a state filter (0% or less in one state, +1% or more in
   the other) is not met: no filter. Also run: where SPY stood against its own open when an idea was listed does not
   separate them (with it 97 ideas +0.07%, against it 90 ideas +0.11%), and SPY's own direction so far continued on 7 of
   14 days at 10:15, 6 at 11:20 and 3 at 13:15. What does separate is the time of listing: 10:16 check 123 ideas, 57%
   right, 31% paid, +0.43% (10 of 14 days positive); 10:45-12:00 38 ideas, 32%, 8%, -0.83% (2 of 12 days); after 12:00
   26 ideas, 42%, 12%, -0.19%; morning list 64 ideas, 58%, 41%, +0.01% (calls +0.61%, the 15 puts -1.96%).
   **Applied 2026-11-18 (owner: "change it your way"; the once-a-week limit waived by the owner for this):** the 11:21
   and 13:16 check-ins are off and the 10:16 one judges the put mirror; lists are four ideas in the morning and three at
   10:16, no controls; sector_move is no longer listed; the sniper is named only on a rating or target change. All of it
   rests on stock moves in three weeks of a falling market (SPY -4.4% on the month): items 73 and 74 are the checks.
   **Run 2026-11-29, real option prices (zoh/research/line3.py):** the 91 intraday ideas of 10-29 to 11-20 at the listing
   minute, 0.20 delta on the nearest expiry, trail after doubling or 15:45, 10% a side. Past 3% at the extreme -66% /
   -72% / -79% (8, none won); past 3% off it -14% / -31% / -44% (26); within 3% at the extreme -44% / -49% / -54% (16);
   within 3% off it -25% / -34% / -39% (41); all -29% / -34% / -38%. Since 11-06: past 3% off the extreme -58% without
   the best two (19), within 3% -37% (43). Bar not met: "past the 3% line" is not cleared. The extreme is the worst place
   at either distance (T3's first half holds, on 24 ideas); the 3% line does not separate; every group loses a third.
74. **The 10:16 put mirror and the time of day, on real option prices (2026-11-18).** Mirror ideas listed at the 10:16
   check were right on 10 of 12 (+1.70%, +1.17% without the best two, 7 days: 11-03 to 11-17), the ones judged at 11:21
   on 2 of 8 (-0.72%); all puts listed at 10:16 +1.20% (53 ideas, 12 of 14 days positive) while SPY fell from 10:16 to
   the close on 9 of those 14 days, and after the market the type is -0.32%: what paid was the sector continuing down,
   not the choice of the weakest name. Questions, real option bars, 10% costs each way, last 3 months first and without
   the best one and two: (a) on every day since 2025-11 that SMH gapped up or bounced and was below its open at 10:15
   with its one-month return negative, a 0.2-delta put bought at 10:16 on the weakest chip mega cap below its open,
   against the same on SMH or QQQ itself and on the name with the tightest same-day spread; (b) the same entry at 11:21
   and 13:16; (c) the same on months when SMH's one-month return was positive (does the mirror need a falling theme?).
   Bar, written before the run: the 10:16 entry positive without its best two over the last 3 months and better than
   the 11:21 entry, or the mirror goes back to being an idea, not a pick; if the index or ETF put does as well as the
   weakest name, the mirror buys the ETF (same-day expiry, tighter spread). Until it has run the mirror stays shadow-only.
   **Stock-move version run 2026-11-18 after the close** (5-minute bars, SIP, 2024-11-01 to 2026-11-18, SMH, QQQ and
   11 chip names; a put from the entry time to the close on the chip name furthest below its own open; falling month =
   SMH's close against 22 sessions earlier). Days SMH is below its open at the entry time, two years:
   | month | entry | days | weakest name: right / paid / avg / without best two | SMH itself |
   |---|---|---|---|---|
   | falling | 10:15 | 99 | 58% / 38% / +0.67% / +0.51% | +0.31% |
   | falling | 11:20 | 100 | 49% / 33% / +0.31% / +0.16% | +0.15% |
   | falling | 13:15 | 91 | 48% / 24% / +0.17% / +0.04% | +0.11% |
   | rising | 10:15 | 151 | 46% / 25% / -0.23% / -0.32% | -0.09% |
   | rising | 11:20 | 139 | 48% / 17% / -0.02% / -0.09% | -0.04% |
   | rising | 13:15 | 134 | 46% / 16% / -0.22% / -0.27% | -0.11% |
   Requiring a gap up of 0.3% or more adds nothing (falling, 10:15: 51 days, 53% right, +0.69%, +0.37% without the best
   two; rising, 71 days, -0.34%). Every day regardless of SMH (falling, 10:15): 173 days, +0.25%. Last 3 months
   (63 sessions), falling, SMH below its open at 10:15: 23 days, 39% right, 30% paid, +0.22%, **-0.40% without the best
   two** (median -0.43%); with the gap up, 15 days, 40%, +0.07%, -0.64%. By half-year (falling, 10:15): 2024-11 to
   2025-04, 41 days, 66% right, +0.76% (+0.50%); 2025-11 to 2026-04, 18 days, 61%, +1.28% (+0.43%); since 2026-05, 37
   days, 46%, +0.29% (-0.12%). The late-arming case (SMH above its open at 10:15, below at 11:20, falling month): 16
   days, 38% right, -0.36% (-1.10% without the best two), SMH -0.14%. Same days, later entry (falling, armed at 10:15):
   SMH put +0.31% from 10:15, +0.19% from 11:20.
   **Read:** (c) is answered on stock moves: the mirror needs a falling theme (one side only: a condition, not a rule).
   (b): earlier is better in falling months and a late-arming mirror loses; nothing for a later check-in to buy. (a):
   the last 3 months fail the bar (not positive without the best two), so from 11-19 the mirror is an idea, not a pick,
   with the falling-month condition written in (CLAUDE.md T2, PR #130). Still owed: the same on real option prices,
   which decides whether it is picked again and whether it buys the name or the ETF.
   **Nine sectors, same evening (owner: "this is only the chip sector").** The same run on the sector ETF and its mega
   caps: software (IGV: MSFT, ORCL, CRM, NOW, ADBE, PLTR), internet (QQQ: META, GOOGL, AMZN, AAPL, NFLX, TSLA), banks
   (XLF: JPM, GS, BAC, MS, WFC), health care (XLV: UNH, LLY, JNJ, ABBV, MRK), energy (XLE: XOM, CVX, COP, SLB), consumer
   (XLY: HD, MCD, NKE, LOW, SBUX), staples (XLP: WMT, COST, PG, KO, PEP), industrials (XLI: CAT, GE, BA, HON, UNP).
   Put on the weakest name from 10:15, ETF below its open, two years:
   | sector | falling months: days / right / avg / without best two | rising months: days / avg |
   |---|---|---|
   | chips | 99 / 58% / +0.67% / +0.51% | 151 / -0.23% |
   | software | 109 / 56% / +0.30% / +0.20% | 144 / -0.14% |
   | internet | 83 / 60% / +0.13% / -0.01% | 152 / +0.29% |
   | energy | 96 / 52% / +0.07% / -0.03% | 143 / +0.13% |
   | health care | 105 / 47% / -0.01% / -0.11% | 122 / -0.10% |
   | consumer | 105 / 51% / -0.02% / -0.08% | 139 / +0.07% |
   | staples | 117 / 49% / -0.02% / -0.06% | 133 / +0.12% |
   | industrials | 97 / 39% / -0.17% / -0.24% | 157 / +0.12% |
   | banks | 95 / 38% / -0.31% / -0.38% | 140 / +0.01% |
   | the eight without chips | 807 / 49% / 0.00% / -0.02% | 1130 / +0.07% |
   Without chips no entry hour differs (falling: 10:15 0.00%, 11:20 +0.02%, 13:15 +0.03%) and a late-arming mirror is
   -0.02% (165 days); the every-day control is 0.00% (1,468). Last 3 months, falling: software +0.80% (11 days, +0.18%
   without the best two), staples +0.36% (13), chips +0.22% (-0.40%), the eight together -0.02% (123). **Read:** the
   mirror is a chip pattern (and perhaps a software one), not a theme rule; one clearly positive sector of nine may be
   luck or chips' drawdowns in the window. CLAUDE.md T2 now lists it for chips and software only (PR #131). The
   option-price run should cover chips and software and report both.
   **Option-price run 2026-11-22 (WEEK47.md).** Falling months, the ETF below its open at 10:15, a put on the weakest
   name, nearest expiry, sold at 15:45, 10% costs. Chips at 10:16, 0.20 delta: 96 trades, 26% win, +4% / -15% / -22%;
   last 3 months (23) -36% / -45% / -52%; with the live exit -1% / -12% / -14%; 0.35 delta -10% / -15% / -19%. SMH
   itself +9% / -7% / -19% (last 3 months -6% / -19% / -29%); a QQQ same-day put on the same mornings -10% / -21% /
   -28%. Software, weakest name: -16% / -21% / -25% (live exit -3% / -5% / -7%). Chips at 11:21: -14% / -18% / -21%.
   **Bar not met** (nothing positive without its best two, on any leg, strike, exit or hour). The mirror goes from
   the trial shelf to the observations and is no longer listed as an idea; the later check-in stays off (T1's
   question is answered: there is nothing for it to buy).
75. **Holds across the night instead of same-day options (2026-11-18, owner: "we need methods that can really be
   used").** OVERNIGHT_HOLD.md: over ten years SMH made +29% a year overnight and +2.5% in the daytime, NVDA +50% and
   +10%, AMD +53% and +9%, AVGO +39% and -0.3%, AMZN +28% and -3%; in falling months the overnight leg was still
   positive on the chip names (AMD +0.165% a night, AVGO +0.168%, SMH +0.051%, after cost); SPY's overnight leg does not
   beat holding it. Every rule here trades the daytime leg. Question, real option bars, two years, 10% costs each way,
   rising and falling months apart, last 3 months first, without the best one and two: a call nearest 0.50 delta on the
   nearest expiry at least two days out, bought at 15:50 and sold at 09:35 the next session, on SMH, NVDA, AMD, AVGO
   (and AAPL, XLV as the names where the night made nothing), every night; against the same call bought at 10:00 and
   sold at 15:45. Bar, written before the run: the overnight call positive without its best two in both kinds of month
   on at least three of the four chip names and better than its daytime twin, or it stays an observation. If it
   passes, a shadow variant holds one such call a night; nothing real before 20 shadow nights.
   **First cut 2026-11-22, last 3 months only (WEEK47.md).** 63 nights, SMH / NVDA / AMD / AVGO, 228 night calls:
   before any cost -5% / -7% / -8% a night, at 2% a side -9%, at 10% -23%; the daytime twin -10% before costs. The
   stocks' own night was -0.07% in the window. By SMH's month: rising (28 nights) -16%, falling (35) +4% / +1% /
   -1%, before costs. Negative on its last three months before costs, so it is a reject and the two-year run is
   not owed. (At 31 nights the same table read +7.8% a night; the other 32 took it to -5%.) AAPL and XLV not run.
76. **The upgrade bought at the open, without the 09:32 gate (2026-11-18).** R4's 340 events were kept only when the
   stock was not against the rating at 09:32 (slowdrift.gather), so "+0.92% from the open" is conditioned on the first
   two minutes; a person buying at the open cannot apply that gate. Collected the same evening: every strict pre-market
   upgrade or downgrade headline since 2024-02 on the same 130 names, ungated, with the first print, the 09:30
   minute's VWAP, 09:31, 09:32, 09:35 and 10:00, and the opening auction where the API gives it. Question: the stock
   from each of those prices to the close (and to 10:00 and 12:00), minus SPY over the same minutes, by rising and
   falling month, by sector (the 25 tech-heavy names against the 105 others), by gap size, last 3 months first, after
   0.1% a round trip. Bar, written before the numbers are read: from a price a person can get (the 09:30 VWAP or
   later) at least +0.30% to the close after cost over 300 or more events, positive in both kinds of month and in
   both groups of names and without its best five; then a shadow variant buys the stock (not an option) at the open
   and sells at the close, and R4 is rewritten on the ungated numbers either way.
   RUN 2026-11-19 (RATING_BUYABLE.md): the news endpoint gave only 2026-04-29 onward, 124 upgrades. From the VWAP
   +0.26% (-0.08% without the best five; gap under 3%: -0.05%). Bar failed; no shadow stock variant. R4 rewritten.
77. **The oversold-ETF rule, as an account and on option prices (2026-11-19, OVERSOLD.md).** DONE 11-29, fails (WEEK48.md, OVERSOLD_OPTIONS.md). RSI(2) below 10 at the
   close with the close above the 200-day average, out at the first close above the 5-day average: 1,145 trades on 14
   ETFs over ten years, 70% win, +0.37% a trade after cost, positive in rising and falling months and in eight of ten
   years. But as an account 4-7% a year against 14% for SPY held (the money is idle most days), half of it gone when
   bought the next morning, and the last 3 months are negative (39 trades, -0.40%). Two things owed, neither urgent:
   (a) on real option prices since 2024-02 (SPY, QQQ, SMH, XLK): the call nearest 0.70 delta expiring 2 to 4 weeks
   out, bought at 15:50 on the signal day, sold at the close that ends the stock trade, 10% costs; (b) the same
   trades run as a $500 ledger, one contract at a time. Bar, written before the run: positive without its best two
   over the last 3 months and over the whole period, in rising and in falling months, and as an account ahead of SPY
   held over the same span. My guess before the run: it fails (a 3.6-day hold pays theta, and volatility falls on the
   bounce). If it fails it stays an observation and is not run again.
   **Run 2026-11-29 (zoh/research/oversold_options.py):** 116 signals on SPY, QQQ, SMH, XLK since 2024-02, 91 priced.
   10% a side: -7.7% / -8.8% / -9.5%, last 3 months -29% / -34% / -41% (10), falling months -15%, rising -7% without the
   best two. 5%: +2.1% / +0.8% / +0.1%. 1% (an in-the-money SPY or QQQ call): +10.6% / +9.2% / +8.4%. The last 3 months
   lose at every cost (the stock rule too, -1.9% without its best two). One contract $1,610 at the median: a $500 ledger
   holds almost none. Fails the bar; an observation, not run again. The daily stock record goes on as an observation.
78. **Rating changes from a price a buyer can have, two years (2026-11-19).** Tonight's ungated sample is short: the
   news endpoint returned nothing before 2026-04-29 (and 33 of the 125 gated events of the same window were not in
   it), so 124 upgrades and 121 downgrades, 2026-05 to 2026-11. In it: every upgrade bought at the 09:30 VWAP +0.26%
   after 0.1% (52% right, -0.08% without the best five); 44% pass the 09:32 gate and those are +1.24% from the open
   but +0.54% from 09:32 (-0.13% without the best five); with the gap under 3% (a rating change alone, 100 events)
   -0.05% ungated and +0.03% gated from 09:32; the gap of 3% or more (22, mostly the day after a report) +1.83%.
   Downgrades: nothing from the open (+0.03%), but short from 10:00 +0.38% (58% right, +0.22% without the best five,
   both halves and both kinds of month positive). That last one is the best of fourteen cells looked at after the
   fact, so it is tested where it has not been looked at: the gated two-year sample (slowdrift_wide_events.json, 502
   events on 105 names, 377 of them before 2026-04-29), minute bars, from 09:32, 09:35, 09:45 and 10:00 to the close,
   after 0.1%. Bars, written before the run: (a) downgrades, short from 10:00, events before 2026-04-29: at least
   +0.20% and positive without the best five, in rising and in falling months; then it is an observation worth an
   option-price run, otherwise it is dropped. (b) upgrades with the gap under 3%, from 09:32, all two years: at least
   +0.30% and positive without the best five, in both kinds of month; otherwise R4 is rewritten to say the open-to-
   close number is the gate's own first two minutes and goes back on trial.
   RUN 2026-11-19 (RATING_BUYABLE.md): (a) -0.15% on 153 unseen downgrades (47% right): failed, dropped. (b) +0.04%
   from 09:32 on 219 upgrades (-0.13% without the best five; rising -0.04%, falling +0.20%): failed. R4 now reads
   "in the price by 09:32"; the sniper's rating class keeps only its shadow samples (T4, item 70).
79. **"It works in some stretches and not in others" (owner, 2026-11-19): can the stretch be told beforehand?** On the
   oversold-ETF rule, 2017-2026, per entry day (547): this quarter against the next, correlation -0.10 (39 quarters);
   after a losing quarter the next averaged +0.49% (6 of 7 positive), after a winning one +0.12%; taking it only when
   its last 20 finished entries averaged above zero: taken +0.24%, skipped +0.44%. Holding SMH, QQQ or NVDA over the
   night or through the day: correlations between -0.16 and +0.24 (40 quarters; none separable from zero). So "it has
   been working" told nothing about the next stretch. A state read on the entry day did separate: with SPY's 20-day
   volatility in its lowest third (under 9% a year) the rule made -0.03% (182 days) against +0.44% on the rest (364),
   and 8 of its 12 worst entries came with SPY within 2% of its one-year high: the first dip from a calm high. That
   split was found after the fact, so it is run on years not looked at: the same 14 ETFs (those that existed),
   2005-2016, daily bars from Yahoo's public chart endpoint. Bars, written before the run: (a) the rule itself at
   least +0.20% a trade after 0.05%, positive in rising and in falling months; (b) the calm state, same threshold
   (SPY 20-day volatility under 9%): at most +0.05% and at least 0.20 points below the rest; (c) quarter against next
   quarter: reported, no bar. If (b) passes it is a Switch candidate for the rule; if it fails it was a pattern in
   one decade. Also owed: the same quarter-to-quarter question on our own option rules, which have 11 quarters of
   real prices, too few to answer it yet; until it can be answered, "lead with the last 3 months" in the review
   protocol is a habit, not a tested rule.
   RUN 2026-11-19 (OVERSOLD.md): (a) passed: 1,337 trades, 74% win, +0.37%, rising +0.28%, falling +0.51%; losing
   years 2008 and 2011. (b) failed: calm +0.28% (173) against +0.31% (365). (c) 46 quarters, correlation -0.14; taken
   after a good stretch +0.24%, skipped +0.58%. The rule goes on trial as a shadow record; the switch is dropped.
80. **Streaks and the day after a big down day (2026-11-19).** Run the evening SPY closed -2.9% from its open, on SPY
   and QQQ daily bars 2004-2026 (two samples, 2004-2016 and 2016-2026), read without a bar written first: a run of 2
   to 5 sessions closing below the open says nothing about the next one (51-55% up against 54%); a gap up of 1% or
   more closed above its open 59-61% of the time; the day after an open-to-close of -2% or worse SPY closed above its
   open 61% (+0.36%, 77 days) and 57% (+0.45%, 51 days), QQQ 52% and 60%. For Sunday: (a) add the streak line to R1
   (it is a twenty-year negative result; the weekly move onto the Rules shelf was used on 11-19 for R4); (b) the
   bounce after a -2% day, with the bar written here before any further cut: split on SPY's one-month return and on
   VIXY's level, IWM and DIA as the names not looked at; a Switch candidate for `p_up` only if it is at least 58% up
   and +0.25% on IWM and DIA together in both halves of the sample. Until then it is a base rate quoted in the
   morning file, not a reason to bet.
   **RUN 2026-11-22 (WEEK47.md).** (a) The streak line waits a week: this week's one move onto the Rules shelf is R7
   (item 82). (b) IWM and DIA together, the day after each one's own -2% day: 2004-2016, 237 days, 57% up, +0.39%;
   2016-2026, 156 days, 64%, +0.42%. **Bar not met** (57% in the first half, a point under 58%). By the split
   written with the bar: in a falling month 59% and 64% up, +0.54% in both halves; in a rising month 52% and 60%,
   -0.04% and +0.02%. On option prices there is no sample to speak of: ten such mornings on SPY since 2024-02, a
   0.35-delta call from 10:00 to 15:45, a cent a leg: +30% / -46% / -58%, all of it 2025-04-09. So it stays a base
   rate for the morning file, in falling months only, and never moves `p_up` across the call bar by itself.
   Brier, 21 mornings: 0.243 against 0.250 for a flat 0.50 (week 47 alone 0.253).
81. **Were our real fills at real prices? (2026-11-19, from the other side's fill audit.)** On 11-19 the paper broker's
   quotes for same-day SPY puts stood at the previous close from 09:40 to 10:00 (a 733 put booked at 5.61 while it
   traded at 1.82-2.31), and their orders filled there; their 232 earlier SPY fills were all inside the minute's
   traded range. We placed no order that day. Owed: every real fill of ours since 2026-10-13 against the option's
   minute bars around the fill (inside the range of the minute before to the minute after, or not), and the same for
   the shadow entry quotes of 11-19 had a rule fired. If any real fill is outside the range, a check goes into the
   bot before the order (the quote against the contract's latest trade, skip when they differ by more than a set
   share) as a bug fix; if none is, the item closes with the count.
   Note 11-20: in this container the option *snapshot* endpoint is 15 minutes behind with current time stamps (the
   141 put showed 2.56 at 10:03 when it traded 1.30-1.57); only minute bars older than 15 minutes are true. The bot's
   own quote at 10:01 (1.28) matched the traded range, so the workflow's quotes were live that day.
   **RUN 2026-11-22 (FILLS.md, fills.json).** 51 real fills: 43 inside, 8 outside, all eight on thin single-stock
   contracts bought by the sniper, the pick or leader_follow; seven are 3% to 20% from the nearest print, one (GEV
   935C, 10-30) was bought at 2.15 against prints of 0.07 to 0.72 and cost $215 of the $650 lost since 10-13. Every
   SPY, TSLA and NVDA fill is inside. The check is in the bot (`MAX_OVER_LAST`: an ask more than double a print of
   the last 15 minutes is treated like a wide quote). Closed.
82. **The other side of our own trades: selling instead of buying (2026-11-20, owner: "if I want to find the gold
   mine, what methods do you have?").** Two months of records say the buyer of same-day options loses on average (the
   shadow record about -22% a trade; every buying rule tested on real prices is negative or lives on one or two
   trades; 14 trades were right on direction and still expired at zero). The seller collects that. Test on the real
   option minute bars we hold (2024-02 on), SPY first, same-day expiry, defined risk only: a credit spread that sells
   the option nearest 0.30 delta and buys the one five points further out, one spread, entered at 10:00, held to
   15:45 or closed when it costs twice the credit to buy back. Three versions: (a) both sides every day (call spread
   and put spread); (b) only the side against the 10:00 move from the open; (c) only on days SPY is within 0.5% of
   its open at 10:00, the days the open-drive rule stays out. Costs 10% of each leg's price each way (5% as a
   bracket). Reported per trade, without the best five and also without the worst five (a seller's risk sits in the
   worst days), by rising and falling months, the worst day and the worst month, and as a $5,000 account doing one
   spread a day next to SPY held. Bar, written before the run: positive after costs over the whole span and over the
   last 3 months, in rising and in falling months, the worst month no worse than three average months of gain, and
   every calendar year above zero. It need not beat SPY held, but the note says by how much it does not. 2026-11-19
   and 11-20 (SPY -2.9% and -3.2% open to close) are in the sample and are the days that decide it. If it passes: a
   shadow variant only; a real ledger waits for the owner, who would need a permission level and a margin account for
   spreads (owner, 11-20: "you have to start by buying before you can sell"). My guess before the run: positive on
   average, with the worst two weeks taking back most of it.
   **RUN 2026-11-22 (SELLSIDE.md, sellside.json, zoh/research/sellside.py).** 705 sessions, 1,400 spreads. Per
   spread, version (a): 10% a side -$15.4 (1 month of 34 above zero), 5% -$7.9, 2% -$4.0, a cent a leg -$2.3, the
   trade price both ways +$2.5 on about $445 at risk. (b) against the 10:00 move: -$16.3 at 10%, +$1.1 at no
   cost; with the move -$14.6 and +$4.0. (c) flat days: -$14.1 and +$3.0. Without the stop, a cent a leg: 72% win,
   -$2.9, worst spread -$462. 2026-11-19 and 11-20: the put spreads stopped at -$88 and -$93, the call spreads kept
   +$87 and +$80. **Bar not met at any cost**; even at no cost the last 3 months and the falling months are below
   zero. My guess (positive on average, the worst weeks taking most of it back) was wrong: there is no average to
   take back. No shadow variant. It becomes R7 in CLAUDE.md: SPY's same-day options are priced about right, and what
   either side loses is the quote.
83. **Shadow fills that real money could not get (2026-11-20).** nvda_gapdown_put: the real limit order for the 141
   put at 1.28 (10:01:12) was cancelled unfilled; the contract traded 1.20-1.46 in that minute, its low was 1.28 and
   1.30 in the next two, and the single-stock re-quote cap (10%) did not reach it. The shadow booked 1.28 and took
   +208%. Owed, with item 81: since 2026-10-13, every real entry cancelled unfilled, what its shadow made, and what a
   re-quote of 20% or 30% above the first ask would have paid and made. Bars, written first: (a) if the shadows of
   unfilled real entries average above the filled ones, those shadow rows are flagged and left out of every
   readiness and promotion number; (b) the single-stock cap moves only if the re-quoted fills, at the higher price,
   are positive without their best two.

   **RUN 2026-11-22 (FILLS.md).** Seven orders on six contracts. Their shadows: +29%, -100%, -100%, -98%, +280%,
   +208%: +36% on average against -1% for the 32 filled real rows. **(a) met:** the rows are flagged in
   journal/unfilled.csv (the bot writes each miss from now on) and left out of the leaderboard, the promotion rule
   and the dashboard. **(b) not met:** five single-stock re-quotes at 30% above the first ask: -28% on average,
   -100% without the best two. The 10% cap stays.
84. **S5 retest (2026-11-22, WEEK47.md).** DONE 11-29, bar not met (WEEK48.md). The stored open-drive trades at 0.35 delta, half at 3x and the rest held:
   expiry weeks 30 trades, 20% win, -34% / -59% / -70%; other weeks 138, 38%, +8% / +4% / +0%; expiry weeks are
   the worse in each of 2024, 2025 and 2026. The skip stays. Not asked but seen: the other weeks' last 3 months are
   -13% / -36% / -51% (23 trades), and 2024 and 2025 are negative; the family is positive in 2026 only. For next
   Sunday, bar written now: if the open-drive trades of the last 6 months (other weeks, 0.35 delta, the live exit)
   are negative without their best two on SPY and on NVDA and TSLA alike, the two call ledgers go back to
   shadow-only until 10 shadow signals win 4. Also count (added 11-24, from the other side's note): on how many of the
   stored open-drive days the 10:00 minute was the day's high (calls) or low (puts); context for the result, not a bar.
   **Run 2026-11-29:** opengate.json plus the three live signals since 11-12 (all lost), other weeks, 0.35 delta, each
   ledger's exit. On the days the live rule trades, last 6 months: SPY +65% / +27% / -20% (6), NVDA+TSLA +44% / +25% /
   +8% (29): not both negative, the ledgers stay. Counting every weekday it would be met (SPY -47% on 8, NVDA+TSLA -7%
   on 40), and the weekday filters were chosen on this history. Last 3 months on the live days: SPY -93% without the best
   two (4), NVDA+TSLA -70% (16). Context from SIP minute bars: the 10:00 minute was the rest of the day's extreme on 14
   of 141 days (10%; SPY 7 of 42, the stocks 7 of 99), 5 of 28 in the last 3 months; those trades lost everything.
85. ~~**Not run this week:** 73 and 77.~~ Both run 2026-11-29 (above).
86. **SPY's large gaps down, open to close (2026-11-25).** DONE 11-29, an observation (WEEK48.md). That morning SPY gapped -2.2% after a second day of AI selling,
   `p_up` was 0.48, and SPY closed +1.9% from its open (low at 09:45). R1 says the night move barely predicts the session
   (corr -0.11), but that is over all nights; nothing on file says what the largest gaps do. On SPY daily bars 2005-2026:
   gaps of -1.5% or worse and of -2% or worse, the share closing above the open, the average open to close, without the
   best one and two, split rising and falling months (SPY's one-month return) and 2005-2016 against 2016-2026, last 3
   months first. Bar written now: it goes on file as a base rate for the pre-market `reasons` only if both decades sit on
   the same side at 55% or more with 40 or more days each; it never moves `p_up` across 0.60 or 0.40 by itself (pre-market
   step 3), and if the decades disagree it is an observation. Context, not a bar: 11-20 (-3.2% from the open after a
   gap up), 11-23 (+5.0% gap, -0.3%), 11-24 (-1.0% gap, +0.5%), 11-25 (-2.2% gap, +1.9%).
   **Run 2026-11-29, SPY daily 2005-01 to 2026-11-27:** gaps of -1.5% or worse 122 days, 47% above the open, -0.01%
   (-0.10% without the best two); decades 42% (65) and 53% (57). Gaps of -2% or worse 66 days, 44%, +0.09% (-0.06%);
   decades 41% (37) and 48% (29). Falling months 51% and 45%, rising months 36% (33) and 40% (15). Last 3 months one day
   (11-25). The decades disagree and neither reaches 55%: no base rate on file.
87. **The gap-reversal reading in the environment file (2026-11-29).** DONE the same day, fails (WEEK48.md). The `gaps`
   line ("the opening direction is often reversed in the session") was quoted in the 11-27 forecast (5 of 6 gaps closed
   against: p 0.45; SPY closed above its open). Bar written before the run: it may shape a day forecast only if, after 4
   or more of the last 6 gaps of 0.3%+ closed against their direction, the next such gap closes against it at least 5
   points more often than all gaps, in 2005-2015 and in 2016-2026, with 100+ days each. Result: 46.8% (385) against
   48.1% (1,292) and 48.3% (404) against 48.5% (1,345); after 2 or fewer, 50.9% and 50.5%. It describes, it does not
   forecast: forecasts stop quoting it as a reason for direction.
88. **The open-drive entry minute: 09:35 against 10:00 (2026-12-01, from the other side's ledgers).** DONE 12-06, fails
   on sample size: an observation; 10:00 stays (ENTRYMINUTE.md, zoh/research/entryminute.py). The other
   Claude runs the same SPY same-day contract and exits from two entry times: 09:35 (24 days, +0.86 a dollar, +0.14
   without the best three, median -0.38) and 10:00 (32 days, +0.15, -0.38 without the best three, median -0.91). Our
   spy_open_drive enters at 10:00, and on 141 stored days the 10:00 minute was the day's extreme 10% of the time (all
   those trades went to zero). Test on stored SPY 1-minute bars and real same-day option prices (2024-02 onward): the
   open-drive rule at 10:00 (0.5% from the open, 0.35 delta, the live exits) against the same rule at 09:35 with the
   threshold scaled to the time (0.25% from the open) and against 09:45 (0.35%); last 3 months first, rising and
   falling months split on SPY's one-month return, without the best one, two and three, at a cent a leg and at 10% a
   side, and as an account against SPY held. Bar written now: an earlier entry replaces 10:00 in spy_open_drive only if
   it beats 10:00 without its best three in rising and in falling months at both costs, on 100 or more trades; one side
   only makes it a shadow challenger with that side as its condition; otherwise it is an observation. Nothing moves
   before the run (one day of the other side's numbers is not evidence). The replay harness (zoh/replay.py) checks the
   changed timing against the live loop before any config change reaches main.
89. **Carrying a sniper contract into its expiry day (2026-12-02).** DONE 12-06, bar not met: the carry stays (numbers
   below). catalyst_open_hero bought META's 12-02 660C on
   the 12-01 upgrade at $0.86; it was $2.30 at 15:45 (2.7x, peak $3.45) and was carried as the catalyst variants are;
   META opened lower and the contract expired worthless (-$344 on four). The October test that let catalyst variants
   carry (Item 7: strict upgrades carried +12% against -13% sold at 15:45, 66 trades) was negative without its best two
   (-16%), and it did not split by days left to expiry. Test on the stored upgrade events and real option prices: sold
   at 15:45 on the entry day against carried, split by whether the contract expires the next session, two to four
   sessions out, or later, and by whether it stood at 2x or more at 15:45; last 3 months first, without the best one and
   two, at 10% a side. Bar written now: a carry exception (sell at 15:45 when the contract expires the next session, or
   when it is at 2x) goes into the catalyst variants only if selling beats carrying in that slice without the best two in
   rising and in falling months, on 30 or more trades; otherwise the carry stays as it is. Shadow-only variants, so
   nothing here touches real money; one day is not evidence.
   Result (exits.json, strict upgrades, 0.10 delta, real prices to 2026-10-16, 10% a side; average / without the best
   one / without the best two): all 66 carry-eligible, sold at 15:45 -19% / -29% / -35%, carried to expiry +48% / -13% /
   -53%, carried with a trail (armed at 2x, out at 60% of the peak) +12% / -4% / -16%. Expiring the next session (20):
   sold -59% / -64% / -68%, carried +124% / -79% / -100%, carried with the trail -24% / -39% / -49%. At 2x or more at
   15:45 (5): carrying did better. Next session and 2x (the 12-02 META case): no stored event. Last 3 months: 7. No slice
   reaches 30, so the carry stays. Seen on the side: on these 66 a trailed carry lost less than the hero's hold to
   expiry without the best two; catalyst_open_hero holds to expiry by design (it is the fat-tail sample).
   88's result (2024-02-01 to 2026-11-27, real same-day prices, the live exits): the signal is rare. SPY 0.25% from its
   open at 09:35 on 45 days, 0.35% at 09:45 on 62, 0.5% at 10:00 on 60 (about 8% of sessions). Without the best three,
   at 10% a side: 09:35 -19%, 09:45 -44%, 10:00 -22%; at a cent: +4%, -15%, +3%. 09:35 beat 10:00 in rising and in
   falling months at both costs, but on 45 trades, and the bar asked for 100 (at this rate about six more years). The
   other side's own 10:00 count agrees (57 days, +$0.27 a dollar, +$0.02 without the best three). As an account (one
   contract up to half of a $500 ledger, as the live ledger buys) every entry minute ended between $105 and $255 with a
   worst fall of 70-79%: after two or three losses the ledger can no longer buy a contract (09:35 at 10% a side took 13
   trades and skipped 32). That is item 90.
90. **The ledger stake rule as an account (2026-12-06, from 88's account table).** DONE 12-13, no stake rule passes: the rule stays (STAKE.md). A ledger variant buys one contract
   nearest 0.35 delta for up to half its ledger (since 11-09). On the 167 stored SPY open-drive trades every entry minute
   ran the $500 ledger down to $105-255 and then skipped most later signals; spy_open_drive stands at $238 now (half is
   $119, under the usual price of a 0.35-delta SPY contract at 10:00). Test on entryminute.json and the stored
   stock_open_drive and nvda_gapdown_put trades (real prices): the current rule against (a) one contract up to the whole
   ledger, (b) the contract nearest 0.35 delta or the nearest one the half-ledger can buy, whichever is further out, and
   (c) a fixed $100 stake with the ledger refilled to $500 once (the "dead" line stays at $50); each as an account
   (end, worst fall, trades taken and skipped) and per trade, rising and falling months split, at a cent and at 10% a
   side. Bar written now: a stake rule replaces the current one only if its account ends higher with a worst fall no
   deeper in rising and in falling months at both costs, and its per-trade average without the best three is no worse;
   otherwise the rule stays and the skipped signals are recorded as such (they are not losses). Raising risk above the
   phase table is not on offer: (a) is tested to see the cost of the skips, not to adopt it without the owner.
   90's result (stake.py, the stored trades of each rule from $500, the live exits): no stake rule ends above $500 on
   the SPY rule or the stock rule, and none passes the bar. SPY open-drive at 10:00, 60 trades, a cent a leg: the live
   rule ends at $105 (7 taken, 53 skipped), up to the whole ledger $4, at most $100 a trade $380; at 10% a side $149,
   $65 and $297. stock_open_drive, 116 trades at 10% a side: $51, $10, and $1 of $1,000 after the refill.
   nvda_gapdown_put, 131 trades: $448 (39 taken, 92 skipped, worst fall -89%), the whole ledger $0, the further-out
   contract $771 with a worst fall of -97% and $20 and $31 when rising and falling months are run apart, at most
   $100 a trade $519. The $100 rule lost less on SPY by skipping most signals; it passed the bar on one set at one
   cost only. What empties these ledgers is the rule's result without its best trades and a contract that costs
   $100-200 against a $500 ledger, not the stake line. (b) could be run on NVDA only: no further-out prices are
   stored for SPY or the stock rule. The skipped signals are recorded as skipped, not as losses.
91. **T7's gap line measured at the open, not at 08:30 (2026-12-08).** DONE 12-13 on the 60 stored events and 12-20 on 259 upgrades of other large caps: bar not met, T7 stays (GAPLINE.md, GAPLINE_WIDE.md). Two snipers running were inside T7's weak line at
   08:30 and past it at the open, then fell: CRM 12-07 (+1.4% at 08:31, +2.3% gap, -2.2% open to close) and AMAT 12-08
   (+1.4% at 08:30, +1.9% gap, -0.5%; its peers without an upgrade -2% to -3%). The bias file is written before the open and
   catalyst_open buys at 09:31 whatever the open gap was. Test on the stored rating events with real option prices
   (exits.json strict upgrades and the WEEK47 sample of 260 upgrades): the 0.10-delta call bought at 09:31, the live exits,
   split by the opening gap (under 1.5%, 1.5-3%, over 3%) and by the gap net of the stock's sector ETF over the same
   open; last 3 months first, rising and falling months, without the best one and two, at 10% a side. Bar written now:
   catalyst_open skips an entry whose opening gap is past T7's line (1.5% for a target or small-broker change, 3% for a
   major broker's upgrade) only if the past-the-line group is worse than the inside group by 10 points or more without
   its best two in rising and in falling months, with 30 or more events in each group; otherwise T7 stays as written and
   the gap column in the opportunity record (since 12-07) keeps counting. Shadow-only variant: nothing touches real money.
   A third case on 12-10, inside the line at both readings: PFE (HSBC upgrade) +0.2% at 08:30, +1.2% at the open, -2.3%
   open to close on a -2.0% SPY day. Also report the 08:30-to-open change itself (CRM +0.9, AMAT +0.5, PFE +1.0 points) as a split.
   91's result (gapline.py; 60 strict upgrades on our names 2024-03 to 2026-10, the 0.10-delta call at 09:31, 10% a
   side, trail armed at 1.5x, sold on day one): gap under 1.5% -0% / -12% / -20%, 30% above zero (33 events; the stock
   +1.61% open to close, 70% up); 1.5% to 3% -56% / -61% / -68%, none of 9 above zero (stock -1.01%); over 3%
   +13% / -6% / -17%, 56% (18; stock +1.07%). Inside the 1.5% line against past it, without the best two: +2 points in
   rising months, +12 in falling months, on 21 against 18 and 12 against 9 events: no cell reaches the 30 the bar
   asks. Net of the sector ETF's gap the groups do not order either (-25%, -29%, -42% without the best two). The
   change from 08:30 to the open: +0.25 to +1 point of gap was the worst group (-40% / -52% / -58%, 14 events), but
   +1 or more was the best (+89% / +54% / +26%, 9 events): the three December cases (+0.5 to +1.0) sit across both.
   Left open: the 260 upgrades on the 105 other names (WEEK47) were priced only at 0.30 and 0.45 delta and their
   per-event rows were not kept; pricing them at 0.10 delta is the next step before T7 moves either way.
   **Run 2026-12-20, the wider sample (zoh/research/gapline_wide.py, GAPLINE_WIDE.md; rows kept in gapline_wide.json):**
   278 strict pre-market upgrades on 90 large caps outside our 25 (2024-02 to 2026-11), 259 priced: the call nearest
   0.10 delta at 09:31, 10% a side, the live trail, sold on day one. All: -20% / -23% / -25%, 25% above zero (2024
   -30%, 2025 -17%, 2026 -13%). By the opening gap, without the best two: under 1.5% -29% (132 events), 1.5% to 3%
   -28% (76), over 3% -31% (51); at 5% a side -22%, -23%, -23%. Inside the 1.5% line against past it, without the
   best two: -30% against -25% in rising months (83 and 90 events), -39% against -34% in falling months (49 and 37):
   past the line was 5 points better both times, and every cell has 30 or more. The bar (past the line worse by 10
   points in both month types) is not met, this time with the counts it asked for: catalyst_open gets no gap skip
   and T7 stays as written. What the run does show is R4 again at a third strike: the upgrade call lost a fifth of
   its price whatever the gap was, while the stocks closed above their open 55% to 68% of the time. The last 3
   months hold 19 events, too few to read by group. Not covered: target changes (the weak line's own class) and the
   gap net of the sector ETF on this sample.
92. **What the gates keep out (2026-12-10, owner: "你好像什么都没买").** DONE 12-13, descriptive (GATES.md). From 11-16 to 12-10 (19 sessions) the real
   ledgers bought 5 times, all lost (-$490 across ledgers: TSLA call 11-23, SPY call 11-24, NVDA puts 12-02, 12-04,
   12-07); 12-08 to 12-10 none. Next week is December's expiry week, so the three open-drive ledgers sit out 12-14 to
   12-18 too. Count, per real ledger over its whole history and the last 3 months, the sessions each gate kept it out
   (no signal, event day, expiry week, `real_when` off, price over half the ledger, MAX_OVER_LAST, unfilled) and what
   the trade would have made on real option prices on those days (the shadow where one exists, else the 10:00 replay
   on stored prices), without the best one and two. Descriptive: no bar to pass, nothing changes from it alone. If a
   gate's kept-out days came out above the days it let through in both rising and falling months, that gate gets its
   own test item with a bar written before the run.
   92's result (gates.py). Stored history, each rule's live exit: spy_open_drive's signal (SPY 0.5% above its open at
   10:00) came on 29 of 698 sessions; the 18 the filters let through made +76% / +61% / +45% at a cent a leg, the 4 on
   event days all went to zero, the 4 Fridays -12% / -88%, the 3 in expiry weeks -41% / -94%. Its put twin: 32
   signals; 18 let through +9% / -18% / -43%, 5 on event days -40%, 7 in expiry weeks -67%, 2 Fridays both paid.
   stock_open_drive (116 stored signals, 10% a side): let through 34, +74% / +49% / +26% (SMH below its average, the
   real ones, +158% / +117% / +78% on 19; above it -33% / -60% / -77% on 15); event days 21, one above zero (-80%);
   the other weekdays 54, -18% / -27% / -35%; expiry weeks 7, -96% without the best one. nvda_gapdown_put has no day
   filter, but the bot trades a single stock only on a day with a same-day expiry: those 42 made +28% / +23% / +18%,
   the 89 on other days -21% / -23% / -26%. No gate's kept-out days came out above its let-through days in both
   month types, so no gate gets a test of its own. The live record (39 sessions from 10-19): 18 shadow signals on the
   four ledgers; the 13 with a real order made -31% / -53% / -76% (3 above zero), the 5 without one +103% / +59% /
   +10% (4 above zero): two orders cancelled unfilled (SPY 11-09 +280%, NVDA 11-20 +208%), two while
   stock_open_drive was paused after five losses (-83%, +64%), one before the ledgers started. So the answer to
   "bought nothing": signals are rare (4-5% of sessions for each SPY side), the day filters kept out mostly losers,
   and what cost money on the days there was a signal was the two unfilled orders, not a filter.
93. **The last half hour on real option prices (2026-12-11, from LITERATURE.md).** DONE 12-13, fails: an observation (LASTHALF.md). Baltussen, Da, Lammers, Martens (JFE
   2021) and Gao et al. (JFE 2018) put market intraday momentum in 15:30-16:00, predicted by the move from the previous
   close to 15:30, present only on short-gamma days, 55% right, 6.9% a year on futures before costs. spy_open_drive
   holds from 10:00 to 15:45 and is not in that window. Test on SPY same-day options with stored minute prices since
   2024-02: at 15:30, when SPY is 0.5% or more (also 0.3%, 0.8%, and one 20-day average absolute move) from the
   previous close, buy the option nearest 0.35 delta (also 0.50) in that direction and sell at 15:55. Separately with
   the open as the reference. Report the stock move first (15:30 to 15:55, right or wrong, average), then the option at
   the trade price, a cent a leg and 5% a side; last 3 months first; rising and falling months; without the best one
   and two; as a $500 account next to SPY held. Split by the evening's SMH state as a stand-in for short gamma. Bar
   written now: a shadow challenger only if the option result is above zero at a cent a leg without its best two in
   rising and in falling months and over the last 3 months, with 60 or more trades; otherwise it is an observation and
   the note says the effect is too small to buy with an option. Nothing touches real money either way.
   Cuts added 2026-12-11 after reading Gao et al. in full (LEARNING.md), before any run: the signal also as the move
   from the previous close to 10:00 (their predictor) beside the move to 15:30; the days in thirds by the first half
   hour's range; event days (config/macro_events.json) against the rest; and the average signed 15:30-15:55 stock
   move in basis points beside each option row, so the cost can be set against it. The bar is unchanged.
   93's result (lasthalf.py; 711 full sessions 2024-02 to 2026-12, half days left out): the stock does not go on.
   After 0.5% from the previous close at 15:30 SPY continued to 15:55 on 46% of 348 days (-2.2 bp; the average absolute
   move in that window is 13 bp); the last 3 months 28% of 40 (-10.3 bp); rising months 49%, falling 43%. From the
   open 43% (272 days); Gao's signal (previous close to 10:00) 50% of 710 days, -0.4 bp. The 0.35-delta option, a cent
   a leg: -22% / -24% / -25% a trade (the last 3 months -58%, rising months -16%, falling -31%); at the trade price
   -15%, at 5% a side -25%; 0.50 delta -14% at a cent. The contract costs a median $0.30, so a cent a leg is 6.7% of
   it a round trip. None of 22 signal-and-delta pairs is above zero at a cent without its best two in any of the three
   splits. As an account the $500 ledger ends at $11-14 (SPY held: +46%). The cuts: no third of days by the first
   half hour's range, neither event days nor the rest, and neither SMH state has the stock above 48% right. The
   effect in the papers is not in SPY since 2024, on the stock or on the option. Seen on the side: 95.
94. **A threshold scaled to the usual move, and a stop, against the fixed 0.5% (2026-12-11, from LITERATURE.md).** DONE 12-13, fails: the live entry and exit stay (BANDENTRY.md).
   Zarattini, Aziz, Barbon (2024) trade SPY shares from 10:00 when price is beyond max(open, prior close) x (1 + m) or
   min(open, prior close) x (1 - m), m the 14-day average absolute move from the open to that clock time, checked each
   half hour, out when price comes back through the band or VWAP: 9.7% a year unlevered with the stop, 6.2% without
   it, at a share cost we do not have. Test on the same SPY option prices as item 88: (a) entry at 10:00 on their band
   against our 0.5% from the open (trades taken, overlap, result); (b) their later entries (10:30 to 14:00) as a
   separate row; (c) exit on the VWAP or band cross against holding to 15:45 and against the live half_at and trail;
   0.35 delta, the trade price, a cent a leg and 5% a side; last 3 months first; rising and falling months; without the
   best one and two; as a $500 account. Bar written now: the band entry or the VWAP exit replaces the live one on the
   shadow ledger only if it is better by 10 points or more without its best two in rising and in falling months with
   60 or more trades in each arm; the real ledger changes only after 20 shadow trades agree. Otherwise the live rule
   stays and the note says so.
   94's result (bandentry.py; 698 full sessions, every weekday, no live filters on either side). The band at 10:00
   (median m 0.17%) fires on 172 days against 61 for our 0.5%; 39 days have both. Live exit, a cent a leg: ours
   +11% / +3% / -3%, the band -2% / -6% / -10%, the band's first later breakout (10:30 to 14:00, 225 days)
   -15% / -17% / -18%. Without the best two the band is 62 points better than ours in rising months and 29 worse in
   falling months: fails. The exits on our entry: the VWAP stop was hit on 50 of 61 trades and made -14% / -29% /
   -37% against the live exit's +11% / +3% / -3%; the paper's band-or-VWAP stop -4% / -20% / -28%; live plus the VWAP
   stop -5% / -12% / -18%. Each is better than the live exit in rising months (+16 to +29 points) and worse in falling
   months (-29 to -51): fails. On shares the stop cuts a loser at a small cost; on a same-day option the half-hour dip
   through VWAP has already taken most of the premium. As an account every arm ends between $39 and $151. Seen on
   the side: the 22 days our entry fired with the price still inside the band (a gap day drifting back) were the
   worst group (36% right on the stock, -14% / -30% / -47% on the option), and our entry made its money in falling
   months (+32% / +21% / +13% on 44) and lost in rising ones (-43% on 17): item 96.
95. **The last half hour the other way (2026-12-13, from 93's side table).** DONE 2026-12-27, fails: no shadow
   challenger (LASTHALF_FADE.md, zoh/research/lasthalf_fade.py). QQQ 719 and IWM 698 full sessions with same-day
   prints, 2024-02 to 2026-12-23, each on its own move, the option against it at a cent a leg, average / without the
   best one / two. QQQ, previous close to 15:30: 0.35 delta +4% / +2% / -0% (441); 0.50 delta +7% / +6% / +4%, and
   without the best two rising months +2%, falling +3%, last 3 months +20%: the only pair that passes on one fund,
   and at 5% a side it is +0% / -1% / -3%. QQQ, open to 15:30: the last 3 months and the falling months are negative
   at both deltas. IWM: every pair negative at a cent a leg (0.35 delta -18% / -24% / -26%; the contract costs a
   median $0.12, so a cent a leg is a sixth of it) and about zero at the trade price without its best one. 0 of 4
   pairs pass on both funds. The funds themselves went back from 15:30 to 15:55 on 54% (QQQ) and 50% (IWM) of such
   days. (b) SPY 2016-01 to 2024-01 (2,017 full sessions): after 0.5% from the previous close the half hour went on
   50% of 947 days (+0.9 bp), between 47% and 55% in every year: there was no sign to change, and the 46% of
   2024-2026 is the low end of that. An observation (QQQ at 0.50 delta: one fund of two, gone at 5% a side); R7's
   text carries the result. The item as written: 93 found no continuation: after 0.5% from
   the previous close at 15:30 SPY went on to 15:55 on 46% of 348 days (-2.2 bp; 2024 52%, 2025 45%, 2026 43%; the
   last 3 months 28% of 40). Looked at only because of that: the option on the other side at a cent a leg made
   +9% / +6% / +3% (average / without the best one / two), without the best two +8% in falling months, -5% in rising
   months, +29% over the last 3 months. That is the mirror of 22 cells read after the run: an observation, not a
   result. Test on data it was not seen on: (a) QQQ and IWM same-day options since 2024-02, the same signals on each
   one's own move (previous close to 15:30 and open to 15:30, 0.5%), the option on the other side nearest 0.35 and
   0.50 delta, 15:30 to 15:55, the trade price, a cent a leg and 5% a side; (b) SPY's own minute bars 2016-01 to
   2024-01, the signed 15:30-15:55 move by year, to see when the sign changed. Bar written now: a shadow challenger
   that fades the day's move at 15:30 only if on QQQ and on IWM the other-side option at a cent a leg without its best
   two is above zero in rising months, in falling months and over the last 3 months, with 60 or more trades on each;
   one month type only: an observation with that side named. QQQ and IWM share SPY's days, so a pass buys a shadow
   record only, and 30 shadow trades come before any real order.
96. **The month type on the two directional ledgers (2026-12-13, from 92 and 94).** DONE the same day, fails: an observation, no switch (MONTHTYPE.md). Neither rule was split by month
   type when it went live (both before the shelves of 11-18). On stored real prices: spy_open_drive's entry (0.5%
   from the open at 10:00, both sides, a cent a leg, live exits) made +32% / +21% / +13% in falling months (44 trades)
   and -43% / -59% / -76% in rising months (17; calls 2 of 7, puts 1 of 10); 88's table showed the same on the same
   days. nvda_gapdown_put on same-day expiries (10% a side) made +48% / +41% / +34% in rising months (30) and
   -20% / -43% / -69% in falling months (12, 3 won); live since 11-05, a falling month throughout, 1 of 5 and the
   winner went unfilled. Samples of 12 and 17 seen in tests of something else: observations. Test on years they were
   not found on, stock moves only (no option prices before 2024-02), SPY and NVDA 30-minute bars 2016-01 to 2024-01,
   months split on SPY's one-month return the evening before: (a) SPY 0.5% or more from its open at 10:00: the move
   from 10:00 to 15:45 signed the open's way, and the share of days it adds 0.5% or more (about what a 0.35-delta
   same-day option bought at 10:00 needs); (b) NVDA gap down with the stock 0.1% or more under its open at 10:00:
   the move from 10:00 to 15:45, and the share of days it falls a further 1% or more (about what the 0.40-delta put
   needs); every weekday, since same-day NVDA expiries did not exist then. By year as well. Bar written now, before
   the run: a `real_when` month-type condition goes on a ledger (real orders only in its better month type, the
   shadow trading every signal) only if the older years show the same month type better on both measures, the share
   by 5 points or more, over the whole older sample and in at least 5 of its 8 years (counting years with 5 or more
   signals of each type). Otherwise it stays an observation and the ledger trades both month types. If one goes on,
   its come-off bar is 10 shadow signals in the other month type winning 4 or more.
   96's result (monthtype.py, 15-minute bars 2016-01 to 2024-01). SPY 0.5% from its open at 10:00, 162 days: the
   move the option needs (0.5% more by 15:45) came on 34% of the days in rising months (50) and 33% in falling months
   (112), mean +0.07% against -0.12%; the falling months were better on both measures in none of the 4 years with
   enough signals. In the option years the same stock measure reads 12% against 44%, so the pattern is real there and
   absent before. NVDA gap down and under its open at 10:00, 360 days: a further 1% fall on 27% of days in rising
   months (254) and 31% in falling months (106), mean +0.08% against +0.13%; rising months better in 2 of 8 years.
   Neither condition goes on a ledger. On the older years the SPY entry had nothing behind it from 10:00 in either
   month type (53-62% right, about a third reaching 0.5%).
97. **The bot's start without Claude: two weeks' watch (2026-12-20; owner: "先观察两周").** Since 12-20 trade.yml has
   eight night crons and a `wait` job (EVOLUTION.md, week 51). The other way, an outside scheduler holding a GitHub
   token, is the owner's to decide and was put off for this watch. At the review of 2027-01-03, from the Actions
   list (no daily record needed: the runs keep their times): for each trading day 12-21 to 12-31 (eight sessions,
   12-24 a half day) the first run that held the group, its event (schedule or dispatch), when it was created, whether
   it waited, and when its `morning` job started. Bar written now: the night crons are enough if on every one of the
   eight days a scheduled run, not the 08:30 dispatch, had the bot running by 09:30 ET. One day on which no scheduled
   run arrived before 10:00 ET: the outside scheduler goes back to the owner with that day's times. Also report how
   many runs a day end cancelled or skipped. Monday 12-21 is the first real morning for the `wait` job: look at 07:57
   and again at 08:31.

98. **The verdict at the end of January (2026-12-24; owner, after the full review in EVOLUTION.md: "同意 1 月底定论").**
   At the weekly review of Sunday 2027-01-31 Claude reports one of three: continue, change the shape, or stop. The
   lines are written now, before the data, and are not changed before the verdict (a study's own bar is still written
   before its run). A result that changes sign inside its cost bracket counts as not passed.
   **A. Continue** (same-day or nearest-expiry options bought from $500 ledgers) needs one variant in config for which
   all three hold. A1: on the stored real option prices of its study (2024-02 on, refreshed through 2026-12), with its
   live exit and the cost that fits its contract (a cent a leg for SPY and QQQ same-day contracts, 10% a side for
   single-stock weeklies), the average a trade is above zero without its best three in rising months and in falling
   months separately (split on SPY's one-month return as in MONTHTYPE.md); a side with fewer than 12 trades counts as
   not shown. A2: its live shadow record (journal/trades.csv, the rows the leaderboard counts) has 20 or more trades
   and an average above zero without its best two. A3: its growth-optimal fraction on the stored trades (the stake
   that maximises the average log growth, candidate C4 of LEARNING.md), without its best three, is above zero, and
   one contract at its median price is no more than twice that fraction of a $500 ledger.
   **B. Change the shape** (a proposal to the owner, each with its own item and bar; the premises are the owner's) if A
   fails and one of these holds. B1: a variant meets A1 and A2 but not A3; the proposal then names the ledger at which
   one contract is at most half its growth-optimal stake, which is also the smallest real account the rule could ever
   be traded on. B2: a study of another structure run before 01-31 passes the bar written before its run (C1, C2 or
   another; none is promised). B3: a forecast horizon with 40 or more scored direction claims has a Brier score lower
   than that of always saying the sample's own share of up closes (skill beyond drift); the forecast ledger of
   CLAUDE.md's Forecasts section is then proposed in shadow.
   **C. Stop** if none of A, B1, B2, B3 holds. Claude's proposal then: no more real paper orders and no more daily
   judgment files (bias, sniper, ideas, check-in, forecasts, exchange, study); the bot's shadow variants may keep
   running on GitHub's schedule, which costs no usage, read once a week; the repository stays as the record. The
   owner decides, and nothing stops before the owner says so.
   Reported with the verdict whatever it is: real P&L and the ledgers; every variant's live shadow record; S1's and
   S2's counts against their bars; the forecast scores by kind and horizon, and the size question once 40 days are
   scored; item 97; how many sessions the bot ran; the reading errors in the post-mortems.
   Where it stands on 2026-12-24, for the record: no variant meets A1 (spy_open_drive paid in falling months only,
   nvda_gapdown_put in rising months only, MONTHTYPE.md); the nearest to A2 is meta_follow2 with 16 live trades at
   +25% and -8% without its best two; on A3 the first reading gave spy_open_drive at a cent a leg 2.6% without its
   best three against a contract that is 25% of a $500 ledger, and nothing for the other three sets (LEARNING.md,
   12-24). S2: 11 sniper picks since 11-09 averaging -48%. Day forecasts: 21 scored days, direction 0.237.
   The Sundays until then, at most two studies each: 12-27 item 95 and C4; 01-03 the report of item 97 and the
   refresh of the stored-price tables through December (A1's input); 01-10 to 01-24 what A1 and B2 still need;
   01-31 the verdict.

99. **The ledger a one-contract rule needs (2026-12-27; candidate C4 of LEARNING.md, from Thorp on 12-24; it is A3 of item 98).**
   DONE 2026-12-27, bar not met: no proposal (KELLY.md, kelly.json, zoh/research/kelly.py). f* / without the best
   three, for all | rising | falling months: spy_open_drive and its put twin at a cent a leg (60 trades: 17 rising,
   43 falling) 13.7% / 2.6% | 0 / 0 | 21.8% / 8.9%; the same at 10% a side 0 / 0 | 0 / 0 | 6.4% / 0; stock_open_drive
   at 10% a side (116) 0.9% / 0 | 0.7% / 0 | 1.2% / 0; nvda_gapdown_put at 10% a side (131) zero everywhere. One
   median contract is 25%, 27% and 36% of a $500 ledger and 53%, 65% and 58% of the ledgers as they stood on 12-24.
   As accounts with the live rule from $500 / $1,000 / $2,000 / $5,000: spy_open_drive at a cent ends $105 (7 trades
   taken, 53 skipped) / $145 / $5,330 / $8,330 (all 60 taken from $2,000 up); at 10% a side $149 / $92 / $232 /
   $6,211; stock_open_drive $51 / $29 / $66 / $6,152; nvda_gapdown_put $448 / $445 / $438 / $87. The start decides
   whether the ledger lives to take the trades, and no set clears the bar: rising months read zero for every set at
   the cost that fits. The base stays $500; no variant meets A3 of item 98; rerun when the tables are refreshed
   through December (01-03). The item as written:
   On the stored trades of STAKE.md (entryminute.json at 10:00 for spy_open_drive and its put twin, at a cent a leg
   and at 10% a side; opengate.json for stock_open_drive and gapdown.json for nvda_gapdown_put at 10% a side; each
   rule's live exit; every stored trade, whether a $500 ledger could afford it or not), for all trades and for rising
   and falling months (SPY's one-month return the evening before): the trades, the average, the growth-optimal
   fraction f* (the stake that maximises the average log growth) and the fraction past which growth is negative, the
   same without the best three, the median contract as a share of a $500 ledger and of the ledger's present size, the
   ledger at which one contract is f* and half of f*, and the account run in date order from $500, $1,000, $2,000 and
   $5,000 with the live rule (one contract for up to half the ledger). A first reading without the month split was
   made on 12-24 (LEARNING.md): f* 13.7% for spy_open_drive at a cent (2.6% without its best three), zero for the
   other three sets. Bar written now, before the run with the splits: a proposal to the owner for a larger paper
   ledger (B1 of item 98) is made only if some set, at the cost that fits its contract (a cent a leg for SPY, 10% a
   side for the single stocks), has f* above zero without its best three in rising months and in falling months; the
   proposal then names the ledger at which one contract is half of that f*. If no set does, the base stays $500, no
   variant meets A3 on these trades, and the item waits for the tables refreshed through December (01-03). Whatever
   the result, the stake rule itself (one contract, up to half the ledger) is not changed by this item: no
   alternative met STAKE.md's bar on 12-13.

100. **The expiry clock on a week whose Friday is a holiday (2026-12-31).** A calendar fix, not a study.
   `same_day_expiry` (zoh/strategy.py) gives the ten Monday-Wednesday-Friday names a same-day expiry on weekdays 0, 2
   and 4 and every other name on Fridays; on a week whose Friday is an NYSE holiday the Friday expiry falls on
   Thursday, and the bot does not know. On Thursday 2026-12-31 the broker listed NVDA, META and XOM contracts expiring
   that day (checked 08:34 ET) and the champion did not scan. It cost no signal: NVDA opened 0.89% lower, under the
   rule's 1%; meta_follow2's `weekdays` kept it out too, and META was never 2% from its open. To do, through a PR
   with tests and the replay: a helper that maps a holiday Friday's expiry to the session before it, used by
   `same_day_expiry`, by the `weekdays` filter of the variants that follow those expiries (meta_follow2) and by
   realopt's `has_same_day_expiry`. The stored studies are not re-run for it (about ten such days in three years).
   Next such days: Thursday 2027-03-25 (Good Friday) and Thursday 2027-12-23. Not urgent before March; after the
   verdict of 01-31 if the bot goes on.

101. **A put day by three opens: oil up, bonds down, stocks down (2026-12-31, from the morning's count).** Found on
   the morning of 12-31 on that morning's own shape after several cuts: an observation until it holds where it was
   not found. The count (Alpaca raw daily bars, 2016 to 2026-12-30): USO opening 2% or more above its close with SPY
   opening 0.2% or more below its own, 75 days, SPY closed above its open on 37; with TLT also opening 0.5% or more
   lower, 26 days, 7 (27%; mean -0.29%; 2022 one of 7, 2025 two of 4, 2026 three of 13); with TLT flat or higher,
   41 days, 26. The other Claude recomputed it on Yahoo's bars: 76 / 37 and 26 / 7. On 12-31 itself SPY opened
   0.18% lower, short of the count's own line, and closed 0.67% under its open. S4 defines a put day by judgment
   ("aligned macro evidence") on two days of evidence; this would be a measurable form of it. Bar written now,
   before any run: (a) the same three conditions with QQQ, IWM and DIA each in SPY's place (its own gap, its own
   open to close): below the open on 60% or more of the days for at least two of the three, with 20 or more days
   each; (b) SPY's days outside 2026 and inside it separately: 60% or more on both; (c) at option prices: the SPY
   put nearest 0.35 delta bought at 09:35 on those days since 2024-02 (a cent a leg and 5% a side), out at 15:45:
   an average above zero without its best two at a cent a leg, with the number of days stated (it will be under
   20, so a pass is a candidate at most); (d) the mirror (oil 2% lower, bonds higher, stocks higher at the open)
   reported beside it whatever it shows. If (a) and (b) pass: S4's wording gains this as one named form of aligned
   evidence for the SPY call, still under the 0.40 bar and still shadow money. If either fails it stays in
   OBSERVATIONS. It is not one of the studies item 98 waits for; it runs on a Sunday with room.

## Done
- **Items 25, 29, 34 (2026-11-01), SNIPERS_REAL.md / snipers.json:** every pre-market sniper (13 with a
  live entry) and intraday pick (10) since 10-01 on real option minute bars, 10% costs each way. Snipers,
  live entry, sold 15:45: d0.10 -14% / -38% / -57% (avg / without best / without best two), d0.20 -31%,
  d0.30 -24%, d0.45 -23%. A wider delta does not fix it. Entry at 09:40 or 10:00 is no better. The lever is
  the trail arm: half at 3x with the trail armed at 1.5x instead of 2x improves every delta (snipers
  d0.10 -14% -> -7%; intraday carried d0.20 -6% -> +21% / +1% / -21%). The trail arm is an exit rule, so it
  goes to the owner as a proposal. The stock moved our way on 8 of 13 sniper days, but the median move
  (~+1% open to close) seldom pays for a same-day option. GEV 10-30 at a 09:31 entry would have made +166%
  (d0.10); the bias landed at 09:37 and the real entry was 09:38 at a higher price with a zero-bid
  contract (both fixed: routine at 08:20, zero-bid filter PR #89).
- **Item 35 (2026-11-01):** three real exits before 09:45 since 10-01: LITE +16% and ORCL half +20% better
  than the shadow, ORCL trail -31% worse; net -$18. All 30 real entries filled a median 2% under the shadow
  ask and exits a median 1.4% over the shadow price. No change.
- **Item 27 (2026-11-01):** same name in two variants on 7 days. NVDA gap-down days (10-16, 10-30): the
  rebound call lost 100% both times while nvda_gapdown_put won (+48%, +203%). TSLA 10-19 both won, TSLA
  10-26 the later 400C lost. No rule change; see item 36.
- **Item 28 (2026-11-01):** 2 of 10 intraday picks went untraded (INTC 10-26, ORCL 10-27), both before the
  +-15% strike band (PR #83); none since.
- **Item 22 (2026-10-25), WEEK43_EXITS.md / SECTORS.md:** (a) sector ETF follow at 10:00 (lead >= 0.8% beyond SPY):
  negative everywhere, 0.20 delta trail2x -24% / -29% / -33% last 3 months (24), -30% all (157); heating filter
  and bigger leads do not fix it. Rejected. (b) SPY follow-the-open 0.3-0.5% bucket (Mon-Thu, no release/opex):
  take3 -31% / -47% / -64% last year (16), -33% all (23); the >= 0.5% days carry the rule. (c) spy_open_drive
  (>= 0.5%) exits since 2024 (15): take3 +101% / +78% / +54%, half3_trail +97% / +71% / +50%, half3_hold (live)
  +77% / +50% / +27%, hold (live one-contract rule) +53% / +8% / -23%. stock_open_drive (NVDA/TSLA >= 0.8%,
  Mon/Wed) last year (29): hold +85% / +56% / +29% beats take3 +31% / +24% / +16% (last 3 months all negative
  without the best trade). Exit changes for spy_open_drive go to the owner.
- **Item 23 (2026-10-25):** leader_follow by weekday (0.20 delta, trail2x, all): Mon +12% / -2% / -16% (90),
  Tue -5%, Wed -17%, Thu -18%, Fri -27% / -30% / -33% (68); last 3 months Fri -29% / -43% / -54% (9) -> skips
  Fridays from 2026-10-26. Rebound calls are mostly Friday trades and the last 3 months were good (Fri +97% /
  +77% / +55%, 22): no change. megacap_reclaim has no real-price study yet. Carried intraday picks: no
  history to test; upgrade picks carried to expiry stay better than sold the first day (exits.json: +41% / +19%
  / +2% vs -4%, 46-60 trades).

- **Items 12 and 15 (2026-10-18, journal/research/SCANNERS.md + scanners.json, real option prices, 10% costs).**
  - Leader follow (biggest move beyond SPY, ~0.2 delta call, trail2x), last 3 months / all: 5 min >= 1.0%: -21% / -20% (51 / 413); 10 min >= 1.5%: -7% / -11%; **15 min >= 1.5% (live rule): +15% / -14% / -21%** (43), all -10% (363); 30 min >= 2.0%: -6% / -18%. The live entry time is the best one, but it is positive only because of one trade: leader_follow stays shadow, no ledger. 0.30 delta at 15 minutes: +13% / -6% / -12%.
  - Gap-up fade (gap >= 2%, >= 0.2% below the open at 09:45, ~0.15 delta put): last 3 months -5% / -14% / -21% (32), all -14% (381); without the confirmation -39% (94) / -18% (803). Negative on every strike and exit, never fired live: gapup_fade retired. Gap-size buckets in SCANNERS.md.

- **Items 7, 8, 13, 18 (2026-10-18, journal/research/EXITS.md + exits.json, real option prices 2024-02 to 2026-10-16, 10% costs; avg / without best / without best two).**
  - Rebound (champion rule, Mon/Wed/Fri same day, 37 trades in the last 3 months): live 0.08 delta + trail2x **+46% / +34% / +20%**; all 171 trades -33%. Positive recently, negative over 2.7 years: a candidate, and it now trades its own ledger. 0.30 delta + half at 3x: +38% / +25% / +18% (all -10%), the least bad overall.
  - Item 13, Tue/Thu with the next day's expiry (29 trades, last 3 months): negative on every strike and exit (0.08 trail2x -13% / -22% / -29%). rebound_scanner_any retired.
  - Item 7, carry vs 15:45: carried Tue/Thu rebounds -42% vs -13% sold at 15:45 (0.08 delta, last 3 months); strict-upgrade picks carried +12% / -4% / -16% vs -13% / -19% / -23% sold (all 66). Only catalyst variants carry now.
  - Item 8, exits: arming the trail at 1.5x or 1.6x is no better than 2x (rebound +44% vs +46%; META much worse, -7% vs +94%). Tighter trail above 5x helps rebound ex-best but hurts META: unchanged. Half at 3x + trail on strict upgrades: -12% / -40% vs single trail -21% / -57% (last 3 months, 11 trades), also better over all 90: adopted for catalyst_open / catalyst_intraday (half_at 3).
  - Item 18, strike distance on strict upgrades (11 last 3 months / 90 all): 0.10 delta -21% / -16%, 0.20 -29% / -19%, 0.30 -31% / -17%, half / one daily swing out -37% / -31%. No strike makes the mechanical upgrade rule positive; nearer is not better. catalyst_open_near retired. On rebound the near strikes lose less overall but the 0.08 lottery is best recently.
  - meta_follow2 (21 trades last 3 months): 0.20 trail2x +59% / -18% / -29%: positive only because of one trade. Shadow only.
- **Item 19, multi-ledger (2026-10-18, built: zoh/ledgers.py, tests/test_ledgers.py).** A variant listed in config `ledgers` trades real paper orders from its own $500 ledger (20% a trade, one contract up to 30%), own generations below $50, real orders pause after 5 losses in a row and resume after a win; its P&L is kept out of the main ledger by moving the main anchor. Bar for a ledger: positive on real prices over the last 3 months without the best trade. Four pass: rebound_scanner, nvda_gapdown_put, spy_open_drive, stock_open_drive. meta_follow2 (one-trade result) and claude_bias (no real-price history) stay shadow. Ledgers are independent of each other's themes. Review shows a ledger table; journal/ledger_equity.csv gets a row per ledger each day.
- **Item 21 (2026-10-18, COOLCPI.md, FEEDS.md).** Cool CPI call at the close, sold 2 days later, real prices: SPY ATM +4% / -3% / -9% (16), QQQ +0% / -11% / -21%: the 74% underlying edge does not survive option prices. Rejected. IEX vs SIP vs OpenD (315 symbol-days): median difference 4 bp; the 10:00 direction flips on 7 of 315, all with moves under 0.3%, none at >= 0.5% (IEX is ~3% of the volume). The 0.5% / 0.8% gates are safe on IEX.

- **Item 1, champion pick (2026-10-11, journal/research/realopt.json, 211 trades / 72 days, data to 2026-09-14).**
  Choosing one stock per day, at 10% costs:
  | pick | last 3 months (12 days) | since 2026-01-26 (27 days) | all (72 days) |
  |---|---|---|---|
  | list order (today) | -36%/trade | -45% | -65% |
  | largest gap | -67% | -56% | -72% |
  | smallest gap | -36% | -55% | -65% |
  | buy every qualifier, equal split (per day) | -39%/day | -48% | -64% |
  The +49%/trade "all qualifiers" figure for the last 3 months comes from one day (2026-07-17, 13 stocks gapped down and nearly all rebounded 2-6x); without it the basket is -61%/day. Verdict: no pick rule fixes the rule; largest gap is the worst. Keep list order. The MU (10-07) and AAPL (10-09) wins were one-day luck.
  Theme-heating filter not run (needs point-in-time basket returns; carried to next week).
- **Item 6 (partial), sniper entry, open vs +1% confirmation, strict upgrade headlines only:** open buy -3%/trade since 2026-01-26 (18), +33% last 3 months (6); confirm buy -12% (17), +24% (5). Without the single best trade every window is negative (-23% to -63%). Live: catalyst_sniper 0 of 3, catalyst_open 1 of 2 (LITE +113% real). Opening buy is less bad than waiting for +1%.
