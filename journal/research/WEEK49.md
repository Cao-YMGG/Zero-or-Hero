# Week 49 (2026-11-30 to 12-04): the weekly review's tests

Written 2026-12-06. Lead with the last 3 months; every result also without its best one and two trades.

## The week
- Five sessions. SPY 728.32 to 728.08 (-0.03%); -5.1% on the month, back under its 200-day average on Friday (-0.6%)
  after the jobs report (-6,000 against about +86,000). Realized volatility 32% over 10 days, 27% over 20, against 15%
  over a year; 9 days of 1%+ in the last 20. The AI names move together (20-day correlation 0.85 against 0.66 before)
  and SPY and TLT have turned against each other (-0.28 against +0.10). Environment: a pullback.
- Real trades: two, both nvda_gapdown_put, both lost: NVDA 149P 12-02 (-$91) and NVDA 138P 12-04 (-$25). Broker fills
  match trades.csv and the shadows (-$90 and -$27). The account is $48,934.92 with no position. Ledgers:
  nvda_gapdown_put $575, spy_open_drive $238, spy_open_drive_put $500, stock_open_drive $211, main $384.99.
  Every Trade run succeeded; the 12-03 morning routine came two hours late and the bot was started by hand at 10:02
  (two more Trade crons since, PR #146).
- Shadows: ten. One winner each for stock_open_drive (11-30, +$63) and catalyst_open (12-01 META, +81%). The carried
  sniper copies (META 660C, GS 870C, AMGN 497.5C) all expired worthless: catalyst_open_hero is 0 of 11 since 11-06.
- The SPY call: p_up 0.53, 0.53, 0.50, none (late), 0.51; no side taken. Since 10-01, 29 mornings: Brier 0.245 against
  0.250 for a flat 0.50, leaned the right way on 16 of 23, every p_up between 0.44 and 0.58. Still no skill to speak of.
- Forecasts: day 29 claims scored, Brier 0.200 on the 24 with a probability (0.250 is always-0.50), 80% ranges held 5
  of 5; week 5 claims, Brier 0.162 on 4, range 1 of 1. By claim type the close-above-open claim is 0.249 on 6: no skill
  on direction, as the blind test said. The ranges held every time: at 80% one in five should miss, so they may be
  too wide; 40 scored claims are owed before anything is said.

## SUNDAY_TESTS 88: the open-drive entry minute (ENTRYMINUTE.md)
Every SPY session 2024-02-01 to 2026-11-27, the contract nearest 0.35 delta at the entry minute, the live exits:

| without the best three | 10% a side | a cent a leg | trades |
|---|---|---|---|
| 09:35, 0.25% from the open | -19% | +4% | 45 |
| 09:45, 0.35% | -44% | -15% | 62 |
| 10:00, 0.5% (live) | -22% | +3% | 60 |

09:35 beat 10:00 in rising and in falling months at both costs, on 45 trades; the bar asked for 100, which this signal
reaches in about six more years. An observation: 10:00 stays. The other side's own 10:00 count agrees (57 days, +$0.27
a dollar, +$0.02 without the best three). The account view is the finding: one contract up to half of a $500 ledger
ended at $105-255 at every entry minute (worst fall 70-79%), because after two or three losses the ledger cannot buy a
contract and skips the rest. Item 90 tests the stake rule.

## SUNDAY_TESTS 89: carrying a sniper contract into its expiry day
Stored strict upgrades at 0.10 delta (exits.json, real prices to 10-16, 10% a side), average / without the best one /
without the best two:

| | sold 15:45 | carried to expiry | carried with a trail |
|---|---|---|---|
| all 66 | -19% / -29% / -35% | +48% / -13% / -53% | +12% / -4% / -16% |
| expires the next session (20) | -59% / -64% / -68% | +124% / -79% / -100% | -24% / -39% / -49% |

At 2x or more at 15:45 (5 events) carrying did better; next session and 2x together (the META case): none stored. No
slice reaches the 30 the bar asked for: the carry stays.

## Population and decisions
- Ten variants, unchanged. None meets the retirement bar (20+ live shadow trades, clearly negative): since S2 began
  (11-09) catalyst_open has 7 shadow picks (-38%) and catalyst_open_hero 10 (all -100%).
- No rule, switch or stake changes this week. Item 90 written with its bar before any run.
- Owed and waiting on samples: 43 (theme state at entry, forward), 56 (turning-theme filter on catalyst days).
