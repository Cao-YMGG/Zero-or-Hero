# Week 50 (2026-12-07 to 12-11): the weekly review's tests

Written 2026-12-13. Lead with the last 3 months; every result also without its best one and two trades.

## The week
- Five sessions. SPY 728.08 to 705.29 (-3.1%); -7.2% on the month, 3.8% under its 200-day average. The Fed day
  (12-09) closed +0.35% from its open, the CPI day (12-10) -2.0%. Realized volatility 18% over 10 days, 27% over 20,
  against 15% over a year; 8 days of 1%+ in the last 20. SMH -3.1% on the week and -15.8% on the month, NVDA -8.1%
  and -26.6%, META +9.9%, energy -6.5% (oil -7%), small caps -4.6%. The AI names still move together (20-day
  correlation 0.85 against 0.69 before); breadth 34% above the 20-day average. Environment: a pullback, as last week.
- Real trades: two, both nvda_gapdown_put, both lost: NVDA 128P 12-07 (-$80) and NVDA 124P 12-11 (-$102). Broker
  fills match trades.csv and the shadows (-$80 and -$100). The account is $48,752.68 with no position. Ledgers:
  nvda_gapdown_put $393 (four losses in a row; a fifth pauses its real orders), spy_open_drive $238,
  spy_open_drive_put $500, stock_open_drive $211, main $384.75. Every Trade run succeeded.
- Shadows: 10 closed, 2 above zero (meta_follow2 +53% and +67%). The week's three snipers (CRM, AMAT, PFE; all
  upgrades) fell from their open; catalyst_open_hero is 0 of 14.
- Morning calls: 0.48, 0.53, 0.48, 0.50, 0.52, all `none`. Since 10-01: 34 mornings, Brier 0.244 against 0.250.
- Forecasts: day horizon 49 claims scored, Brier 0.209 on 39 with a probability (close above the open 0.239 on 13,
  a quiet day 0.177 on 13, close above the prior close 0.211 on 13); the 80% ranges held 9 of 10. Week horizon 8
  scored, 0.256 on 6: not better than 0.250; ranges 2 of 2. The three claims that missed widely were one day: 12-10's
  fall took out that day's quiet-day claim and range and the week's "no close under 706".

## The tests
| item | question | result | file |
|---|---|---|---|
| 93 | Buy SPY's same-day option at 15:30 the way the day has gone, sell 15:55 | fails: 46% right on the stock, -22% a trade at a cent a leg, 0 of 22 pairs pass | LASTHALF.md |
| 94 | A band scaled to the usual move for the entry, a VWAP stop for the exit | fails: better in rising months, worse in falling months, on both | BANDENTRY.md |
| 90 | Another stake rule for the $500 ledgers | none passes; the rule stays | STAKE.md |
| 91 | T7's gap line at the open | 60 events, no group reaches 30: T7 stays; 260 more events still to price | GAPLINE.md |
| 92 | What the gates keep out | descriptive: the day filters kept out mostly losers; two unfilled orders were the cost | GATES.md |
| 96 | A month-type condition on the two directional ledgers | fails on 2016-2023: no switch | MONTHTYPE.md |

- **93.** 711 full sessions since 2024-02. After 0.5% from the previous close at 15:30 SPY went on to 15:55 on 46% of
  348 days (-2.2 bp against an average absolute move of 13 bp); the last 3 months 28% of 40. The 0.35-delta option:
  -15% at the trade price, -22% at a cent a leg, -25% at 5% a side; a cent a leg is 6.7% of a $0.30 contract. Gao's
  signal (previous close to 10:00): 50% right, -9% at a cent. No cut (first half hour's range, event days, SMH state)
  lifts the stock above 48%. A $500 ledger ends at $11-14. The last-half-hour momentum of the papers is not in SPY
  in the years that can be priced.
- **94.** 698 sessions. The band at 10:00 fires on 172 days (median band 0.17%), our 0.5% on 61. Live exit, a cent a
  leg: ours +11% / +3% / -3%, the band -2% / -6% / -10%, later breakouts -15% / -17% / -18%. The VWAP stop was hit
  on 50 of our 61 trades: -14% / -29% / -37%. Against the live rule, without the best two: +16 to +62 points in
  rising months, -29 to -51 in falling months.
- **90.** On the stored trades from $500: SPY open-drive $105 (live rule), $4 (whole ledger), $380 (at most $100 a
  trade) at a cent a leg; stock_open_drive $51, $10, $1 of $1,000; nvda_gapdown_put $448, $0, $519, and $771 for the
  further-out contract with a 97% fall on the way. The ledgers are emptied by the rules' results without their best
  trades and by a $100-200 contract against $500, not by the stake line.
- **91.** Gap under 1.5%: -0% / -12% / -20% (33); 1.5% to 3%: -56% / -61% / -68%, none of 9 above zero; over 3%:
  +13% / -6% / -17% (18). Net of the sector ETF's gap and by the 08:30-to-open change the groups do not order.
- **92.** spy_open_drive's signal came on 29 of 698 sessions, its put twin's on 32. Event days: 0 of 4 SPY calls and
  1 of 21 NVDA/TSLA calls above zero. Live since 10-19: 13 shadow signals had a real order (3 above zero, -31%),
  5 had none (4 above zero, +103%): two cancelled unfilled (+280%, +208%), two during a pause, one before the start.
- **96.** Written and run the same day, the bar first (commit 37dbdda). On option prices spy_open_drive's entry paid
  only in falling months and nvda_gapdown_put only in rising months. On 2016-2023 stock moves: SPY 34% against 33% of
  days reaching the needed move, NVDA 27% against 31%; neither holds in a majority of years. Observations.

## What changes
- Nothing on the Rules or Switches shelf. R7 gains 93 as evidence; T7 gains 91's numbers; "how rules are kept" gains
  96 as one more short record that was not there on other years.
- No new variant, none retired. Since 11-09 (shadow-only): catalyst_open 9 trades (-46%, 2 above zero),
  catalyst_open_hero 13 (all -100%): neither is at 20. Counted from the start catalyst_open has 22 trades at -21%
  (-38% without its best), past the retirement line; it stays as the sniper's shadow record under S2 and R4, and
  is decided when the count under the 11-18 naming rule reaches 20.
- New on the list: 95 (the last half hour the other way, on QQQ and IWM). Owed: the 260 other-name upgrades of 91
  at 0.10 delta. Waiting for samples: 43, 56. From the learning log: neither C1 nor C2 taken this week.
- Next week is December's expiry week: the three open-drive ledgers sit out (S5); only nvda_gapdown_put can place a
  real order, and one more loss pauses it. 12-24 is a half day; the bot reads the early close from the calendar.
- New code: zoh/research/lasthalf.py, bandentry.py, stake.py, gates.py, gapline.py, monthtype.py; tests/test_lasthalf.py.
  SPY's minute bars are cached outside the repo; half days are left out of minute studies (`full_session`).
