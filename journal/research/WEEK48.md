# Week 48 (2026-11-23 to 11-27): the weekly review's tests

Written 2026-11-29. Lead with the last 3 months; every result also without its best one and two trades.

## The week
- Four sessions and a half day. SPY 716.70 on Wednesday after a -2.2% gap filled (+1.9% open to close), 728.32 on Friday
  (+1.7% on the week, -5.7% on the month). Realized volatility 32% (20 days) against 15% over a year.
- Real trades: two, both open-drive calls, both lost: stock_open_drive TSLA 397.5C 11-23 (1.23 -> 0.01, -$122) and
  spy_open_drive SPY 724C 11-24 (1.73 -> 0.01, -$172). Broker fills match trades.csv; the account is $49,051.16 with no
  position. Ledgers: nvda_gapdown_put $691, spy_open_drive $238, spy_open_drive_put $500, stock_open_drive $211 (paused
  after five losses), main $385.16. Every Trade run succeeded.
- Shadows: eight, one winner (meta_follow2 META 597.5C +262% on the 12:24 trail). The two snipers (KO, WMT) and their hero
  copies went to zero; WMT was right on the stock (+0.95% open to close) with a strike 1.5% out on a half day.
- The SPY call: p_up 0.58, 0.50, 0.48, 0.58; no side taken. Since 10-01, 25 mornings with a p_up: Brier 0.246 open to
  close against 0.250 for a flat 0.50 (close to close 0.235), every p_up between 0.44 and 0.58, leaned the right way on
  14 of 20. Still no skill to speak of.
- Forecasts (since 11-26): one day scored, 9 claims, Brier 0.156; the evening version 0.182, the morning's last word
  0.150. The week (to 12-04) and the month (to 12-31) are not scored yet. One day says nothing.

## SUNDAY_TESTS 84: the open-drive ledgers over the last six months
opengate.json (real 1-minute option prices, through 11-12) plus the three live signals since (all lost), other weeks
only, 0.35 delta, each ledger's own exit (SPY all out at 3x; NVDA and TSLA half at 3x, the rest held):

| | days the live rule trades | every weekday |
|---|---|---|
| last 6 months, SPY | +65% / +27% / -20% (6) | +24% / -9% / -47% (8) |
| last 6 months, NVDA+TSLA | +44% / +25% / +8% (29) | +20% / +6% / -7% (40) |
| last 3 months, SPY | +71% / +11% / -93% (4) | +37% / -17% / -95% (5) |
| last 3 months, NVDA+TSLA | -40% / -54% / -70% (16) | -55% / -65% / -76% (23) |
| since 2024-02, SPY | +27% / +21% / +15% (36) | +16% / +10% / +5% (42) |
| since 2024-02, NVDA+TSLA | +35% / +21% / +7% (38) | -1% / -7% / -12% (99) |

The bar (both negative without the best two over six months) is not met on the days the live rule trades: NVDA and TSLA
are +8%. It would be met counting every weekday, and the weekday filters (SPY Monday to Thursday, the stocks Monday and
Wednesday) were chosen on this same history, so the +8% flatters. The ledgers stay as they are; stock_open_drive is
paused after five losses and trades real only under S1. The last 3 months are bad on every cut. Context asked for on 11-24 (not a bar), from
SIP minute bars: on 14 of the 141 days (10%) the 10:00 minute was the rest of the day's extreme in the trade's direction
(SPY 7 of 42, NVDA and TSLA 7 of 99), and those trades lost everything (-98%, -100%) while the others made +39% (SPY)
and +6% (NVDA, TSLA). In the last 3 months it happened on 5 of 28 days (18%), before on 9 of 113 (8%).

## SUNDAY_TESTS 86: SPY's large gaps down, open to close (2005-01 to 2026-11-27)

| | gap -1.5% or worse | gap -2% or worse |
|---|---|---|
| all | 47% above the open, -0.01% / -0.05% / -0.10% (122) | 44%, +0.09% / +0.01% / -0.06% (66) |
| 2005-2015 | 42% (65) | 41% (37) |
| 2016-2026 | 53% (57) | 48% (29) |
| falling month | 51% (89) | 45% (51) |
| rising month | 36% (33) | 40% (15) |
| last 3 months | one day, 11-25 (+1.9%) | the same day |

The decades disagree and neither reaches 55%: an observation. No base rate goes on file; 11-25's fill was the less
common outcome.

## SUNDAY_TESTS 87 (new, run the same day): the gap-reversal reading
The environment file's `gaps` line ("the opening direction is often reversed in the session") was quoted in the 11-27
forecast (5 of 6 gaps closed against: p 0.45; SPY closed above its open). Bar written before the run: it may shape a day
forecast only if, after 4 or more of the last 6 gaps of 0.3%+ closed against their direction, the next such gap closes
against it at least 5 points more often than all gaps, in both decades, with 100+ days each.

| | all gaps of 0.3%+ | after 4+ of the last 6 against | after 2 or fewer |
|---|---|---|---|
| 2005-2015 | 48.1% against (1,292) | 46.8% (385) | 50.9% (491) |
| 2016-2026 | 48.5% (1,345) | 48.3% (404) | 50.5% (507) |

Fails. The line describes the last two weeks; it says nothing about the next gap. It stays in the environment file and
the forecasts stop quoting it as a reason for direction.

## SUNDAY_TESTS 77: the oversold-ETF rule on option prices
OVERSOLD_OPTIONS.md (zoh/research/oversold_options.py): 116 signals on SPY, QQQ, SMH and XLK since 2024-02, 91 priced;
the call nearest 0.70 delta on the first Friday 14-28 days out, bought at 15:50, sold on the stock rule's exit day.

| | 10% a side | 5% a side | 1% a side |
|---|---|---|---|
| last 3 months (10) | -29% / -34% / -41% | -21% / -27% / -35% | -15% / -21% / -30% |
| all (91) | -7.7% / -8.8% / -9.5% | +2.1% / +0.8% / +0.1% | +10.6% / +9.2% / +8.4% |
| falling months (40) | -12.6% / -14.0% / -15.2% | -3.3% / -4.9% / -6.2% | |
| rising months (51) | -3.8% / -5.8% / -7.0% | +6.3% / +4.1% / +2.9% | |

The last 3 months lose at every cost, and so did the stock rule (-1.9% without its best two). A contract cost $1,610 at
the median ($328 at the cheapest): a $500 ledger holds almost none. Fails the bar; an observation, not run again (as
written before the run). The whole period changes sign inside the cost bracket: on SPY and QQQ, where an in-the-money
call costs about 1% to cross, the stock rule's small edge does reach the option (+5.9% without the best two, 60 trades).

## SUNDAY_TESTS 73: the 3% line and the day's extreme on option prices
LINE3.md (zoh/research/line3.py): the 91 intraday ideas of 10-29 to 11-20 bought at the listing minute, the option
nearest 0.20 delta on the nearest expiry, out on a trail after doubling or at 15:45.

| | stock, listing to close | option, 10% a side |
|---|---|---|
| past 3%, at the extreme | -0.69% / -1.07% / -1.25% (8) | -66% / -72% / -79% (none won) |
| past 3%, off the extreme | +0.11% / -0.15% / -0.41% (26) | -14% / -31% / -44% |
| within 3%, at the extreme | -0.04% / -0.31% / -0.40% (16) | -44% / -49% / -54% |
| within 3%, off the extreme | -0.14% / -0.34% / -0.41% (41) | -25% / -34% / -39% |
| all | -0.10% / -0.19% / -0.27% (91) | -29% / -34% / -38% |

Since 11-06 (the bar's three weeks): past 3% and off the extreme -58% without the best two (19), within 3% -37% (43).
The bar (that group positive and no worse than within 3%) is not met. What the table does say: the day's extreme is the
worst place to list an idea at either distance (T3's first half holds up, on 24 ideas), the 3% line itself does not
separate (-44% against -39%), and a 0.20-delta option on a listed intraday idea loses about a third whatever the group:
the ideas carry no edge an option can buy, which is why the intraday pick is shadow-only (S2).

## The other side
Both sides' 10:00 SPY same-day bets lost this week: our spy_open_drive call on 11-24, their put on 11-27 (bought near
the morning low, $1.50 to $0.01). They are the same kind of bet on the same index and are counted as one.
