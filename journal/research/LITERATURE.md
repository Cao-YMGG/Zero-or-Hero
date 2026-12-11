# What the academic literature says about what we do (2026-12-11)

Owner, 2026-12-11: "去网上找点学术研究". Read after the owner's remark of 12-10 that the real ledgers had bought almost
nothing and that the five real trades since 11-16 all lost.

**中文摘要**：找了十几篇论文，结论大体和我们自己测出来的一致，没有一篇说「买当天到期的期权能赚钱」。
(1) 买当天到期的标普期权，平均是亏的，越虚值亏得越多；卖方在 2022 年以前赚钱，每天都有到期日以后这点钱也没了。
(2) 「开盘走势会延续」在论文里确实存在，但位置是收盘前最后半小时（15:30-16:00），而且只在做市商被迫追涨杀跌的日子有；
我们是 10:00 买、15:45 卖，正好错开。(3) 有一篇用股票（不是期权）做日内顺势，年化 9.7%，靠的是「比平时这个钟点走得远才进场」
加止损，成本只有期权的零头。(4) 分析师升级的涨幅在开盘价里就给完了。(5) 散户在财报前后买期权平均亏 5-14%。
(6) 以日内交易为生的人 97% 亏钱。两项新测试进了周日清单（第 93、94 项），规则今天不动。

How each source was read is marked: **[paper]** the full text was read here, **[abstract]** the abstract only,
**[secondary]** a summary by someone else (SSRN refused the download; numbers not checked against the paper).
A paper is context for a test, never a rule (CLAUDE.md: a rule is written no wider than its own test, on our prices).

## 1. Buying same-day options

- **Almeida, Freire, Hizmeri, "0DTE Asset Pricing" (draft 2025-05-23) [paper].** S&P 500 same-day options,
  2012-01 to 2025-03, bought at 10:00 to 14:00 and held to the close. "Call options experience low returns overall,
  which are decreasing with the strike ... and eventually become highly negative"; put returns "are always negative,
  with statistical significance for OTM puts"; out-of-the-money calls lose more than out-of-the-money puts. Writing
  them "is usually profitable", and the mispricing "is highly profitable before 2022, but dissipates after the daily
  availability of 0DTEs". The bid-ask spread is at its narrowest between 10:00 and 14:00.
  <https://fmai.memberclicks.net/assets/docs/Derivatives2025/Almeida.pdf>
- **Vilkov, "0DTE Trading Rules" (SSRN 4641356, 2023) [secondary: CXO Advisory, Hull Tactical].** SPX, 2016-09 to
  2023-05, entered at 10:00 and held to 16:00: "simple unhedged 0DTE ... strategies seldom paid off gross of costs;
  the variance risk premium was positive but tiny, and most put, call, strangle and spread medians were negative".
  The second summary names buying deep in-the-money calls among the few with a positive median.
  <https://www.cxoadvisory.com/equity-options/0dte-strategy-outcomes>
  **Amended 2026-12-11** from the author's own replication package, read by the study session (LEARNING.md, the 02:10
  entry): both summaries predate two corrections by the author. In 2026-08 he found the bid-ask cost had been charged
  at a hundredth of its size; fixed, "no strategy or basket retains a positive net Sharpe ratio", buying or selling,
  and the conditional rules chosen by a classifier at 10:00 are negative or nil after the spread (682 out-of-sample
  days) with hit rates of 58-69%. At the mid price a call or put bought at 10:00 and held to the close has a median of
  about 0 deep in the money, -75% to -100% at the money and -100% out of the money (2016-09 to 2026-01). So the
  deep-in-the-money line above is "about zero before costs", not an edge.
- **Beckmeyer, Branger, Gayda, "Retail Traders Love 0DTE Options... But Should They?" (SSRN 4404704, 2023)
  [secondary: Bloomberg].** Retail lost about $184,000 a day over the sample and $358,000 a day after daily expiries
  began in May 2022; most of the loss is the spread paid. Later work disputes how well retail trades can be told
  apart in the data. <https://www.bloomberg.com/news/articles/2023-04-21/day-traders-lose-358-000-per-day-gambling-on-zero-day-options>
- **de Silva, Smith, So, "Losing is Optional: Retail Option Trading and Expected Announcement Volatility" (Review of
  Finance 2025) [abstract, as the search returned it].** Retail option buyers lose 5-9% around earnings announcements on average and 10-14% when
  the expected move is large; spreads are widest then. <https://www.gsb.stanford.edu/faculty-research/publications/losing-optional-retail-option-trading-expected-announcement>

**Against our own numbers.** OPENDRIVE.md (1,331 trades since 2024-02): a 10:00 same-day option bought with the open
move lost 26% a trade, median -96%, the same entry and exit as Vilkov's. R7 (SELLSIDE.md) found the seller makes
$2.5 a spread at the trade price and loses at a cent a leg in 2024-2026, which is Almeida et al.'s "dissipates after
2022". R3 (stay out of the report window) agrees with de Silva et al. Nothing here says a buyer is paid for buying;
a buying rule needs direction worth more than the premium, which is what R7 already says.

## 2. Does the open carry through the day?

- **Baltussen, Da, Lammers, Martens, "Hedging demand and market intraday momentum" (Journal of Financial Economics
  2021) [paper].** Over 60 futures, 1974-12 to 2020-05. The return of the **last 30 minutes** is predicted by the
  return from the **previous close** to 30 minutes before the close (so the overnight gap is part of the signal).
  Equity index futures, long or short for the last half hour only: 6.86% a year at 3.96% volatility, right on 55% of
  days, **before transaction costs** ("we do not consider transaction costs ... might not be exploitable to many
  investors"). On S&P 500 days when option market makers are short gamma (2,930 of 6,088 days from 1996) the effect is
  "much more pronounced"; on the other days "there is no significant intraday momentum". The move reverts over the
  next days. Gao, Han, Li, Zhou (JFE 2018) found it first with the first half hour (from the previous close) as the
  predictor. <https://academicweb.nd.edu/~zda/intramom.pdf>
- **Rosa, "Understanding intraday momentum strategies" (Journal of Futures Markets 2022) [abstract].** Out of sample
  the overnight-return signal "disappears"; it depends on the strength of the signal, and "a strategy with thresholds
  delivers higher returns than a strategy that is always active".
  <https://ideas.repec.org/a/wly/jfutmk/v42y2022i12p2218-2234.html>
- **Zarattini, Aziz, Barbon, "Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)" (Swiss
  Finance Institute 24-97, version 2025-02-03) [paper].** SPY **shares**, 2007-05 to 2024-04. A position opens only at
  HH:00 or HH:30, from 10:00, when SPY is outside a "noise area": above max(open, prior close) x (1 + m) or below
  min(open, prior close) x (1 - m), where m is the average absolute move from the open **to that time of day** over
  the last 14 days. Out at the close or when price comes back through the band or VWAP. Results: with the opposite
  band as the only stop 6.2% a year (SPY held: 7.2%, with twice the volatility); with the band-or-VWAP stop 9.7% a
  year, worst fall 12%, right on 43% of days and 37% of trades; the headline 19.6% is that rule with leverage of up
  to 4x sized to volatility. Costs charged: $0.0045 a share. Losing years 2016 (-12.8%) and 2017 (-6.9%), both calm;
  better the higher the VIX; nothing the day after a trend day; better after a few down days. Two of the three authors
  work for trading and trading-education firms. <https://alexandria.unisg.ch/server/api/core/bitstreams/a99aba00-f967-49b3-aceb-f544dc386e0b/content>

**Against our own rule.** spy_open_drive buys at 10:00 when SPY is 0.5% from its **open** and sells by 15:45. The
measured effect in the two JFE papers sits in 15:30-16:00 and uses the move from the **previous close**; our rule is
in the market for the hours those papers say nothing about and leaves halfway through the half hour they are about.
Zarattini et al. do trade from 10:00, but with shares at a cost of 0.001%, a threshold scaled to how far SPY usually
is from its open at that time, and a stop; the unstopped version made less than holding SPY. Our fixed 0.5% is a
threshold in Rosa's sense, which is the one piece that matches. S1 and the 2020-2023 note in SUNDAY_TESTS (down opens
bounced) fit "only on short-gamma, volatile days", but that is a reading, not a test. Two items go on the Sunday
list (93, 94); nothing changes before they run.

## 3. Analyst rating changes

- **Bradley, Clarke, Lee, Ornthanalai, "Are analysts' recommendations informative? Intraday evidence on the impact
  of time stamp delays" (Journal of Finance 2014; draft of 2012-02 read) [paper].** 2002-2007. About 75% of rating
  changes are released outside trading hours, and their effect is in the opening price: close to open +1.83% for
  upgrades (+1.72% without other news the same night) and -1.49% for downgrades. For the changes released during
  the session, the 30 minutes around the true time are +1.83% and -2.10%; the earlier finding of no reaction
  (Altinkilic and Hansen 2009) came from time stamps that were late. The paper does not measure what a buyer at the
  open earns afterwards. <https://www.scheller.gatech.edu/directory/research/finance/lee/pdf/jump2-1-12.pdf>

**Against our own numbers.** R4 measured the part the paper leaves out: from 09:32 an upgrade is worth +0.04% (219
events). The two fit: the news is real and it is paid at the open. An upgrade released **during** the session is
the one case with a 30-minute window left, which is what the 10:16 check-in's "news that broke in the session"
already asks for.

## 4. Expiry week

- **Stivers, Sun, "Returns and option activity over the option-expiration week for S&P 100 stocks" (Journal of
  Banking & Finance 2013) [abstract].** Third-Friday weeks have **higher** stock returns for option-active large caps
  than their other weeks, the week after is modestly weak, and implied volatility declines over the week.
  <https://ideas.repec.org/a/eee/jbfina/v37y2013i11p4226-4240.html>

**Against our own numbers.** S5 skips that week because our calls lost 34% in it (30 trades). A stock that rises
while implied volatility falls is one way a call loses with the direction right, so the two are not in conflict;
the paper is about weekly stock returns, not option prices, and is no evidence for S5 either way.

## 5. Who makes money day trading

- **Barber, Lee, Liu, Odean, "The Cross-Section of Speculator Skill: Evidence from Day Trading" (2011 draft; Journal
  of Financial Markets 2014) [paper, abstract page].** Taiwan 1992-2006: the 500 best day traders of one year earn
  28.1 bp a day after fees the next year, the worst lose 34.2 bp; the profitable group is under 1% of all day traders
  [the 1% figure: secondary]. <https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf>
- **Chague, De-Losso, Giovannetti, "Day Trading for a Living?" (2019) [abstract].** Everyone who began day trading
  Brazilian index futures in 2013-2015 and kept at it for 300 days: 97% lost money, 0.4% earned more than a bank
  teller, and there was no sign of learning. <https://ideas.repec.org/p/spa/wpaper/2019wpecon47.html>

**For the readiness scorecard.** The base rate for "this becomes a living" is under 1 in 100 before any of our own
evidence. The verdict stays "not ready", and "never" stays allowed.

## 6. Read and set aside

- Da, Filippou, Goyenko, Zhang, Zhou, Zhou, "Intraday Option Return Predictability" (2026) [abstract]: patterns in
  delta-neutral straddles (same half hour next day continues; reversal within the day). About volatility, not
  direction; nothing for a one-contract buyer. <https://academicweb.nd.edu/~zda/IntraOption.pdf>
- Lucca and Moench's pre-FOMC drift (Journal of Finance 2015) weakened after 2016 (Kurov, Wolfe, Gilbert 2020)
  [secondary]. We hold nothing into a decision anyway.
- Lou, Polk, Skouras, "A tug of war: overnight versus intraday expected returns" (JFE 2019) [secondary]: overnight
  and intraday returns belong to different buyers and often offset. Agrees with R1 in spirit; not checked further.

## What this changes

Nothing today. Two tests on the Sunday list, bars written there before the run:
- **93**: the last half hour on real option prices (the place the literature finds the effect).
- **94**: the volatility-scaled threshold and the VWAP exit against the fixed 0.5% and the hold to 15:45.

Not found: any paper showing that buying same-day index options on a direction signal pays after the spread. Its
absence is not proof (a rule that pays would not be published), but everything read points the same way as R7.
The corrected Vilkov paper says it most directly: fairly priced at the mid, and the spread decides the sign.
