# The oversold-ETF rule on real option prices (SUNDAY_TESTS 77)

Signals of the stock rule on SPY, QQQ, SMH, XLK from 2024-02-01 to 2026-11-28; the call nearest 0.7 delta on the first Friday 14-28 days out, bought at 15:50 on the signal day and sold at the last trade of the day the stock trade ends. Result per trade: 10% costs each way / 5% (bracket); each cell is the average, without its best trade and without its best two.

| | stock (same signals) | call, 10% a side | call, 5% a side |
|---|---|---|---|
| last 3 months | -1.2% / -1.5% / -1.9% (11, 36% won) | -28.7% / -34.4% / -41.4% (10, 30% won) | -21.2% / -27.4% / -35.2% (10, 40% won) |
| all | +1.1% / +1.1% / +1.0% (116, 80% won) | -7.7% / -8.8% / -9.5% (91, 38% won) | +2.1% / +0.8% / +0.1% (91, 64% won) |
| falling months | +1.1% / +1.0% / +0.9% (52, 77% won) | -12.6% / -14.0% / -15.2% (40, 35% won) | -3.3% / -4.9% / -6.2% (40, 60% won) |
| rising months | +1.1% / +1.0% / +0.9% (64, 83% won) | -3.8% / -5.8% / -7.0% (51, 41% won) | +6.3% / +4.1% / +2.9% (51, 67% won) |
| SPY | +0.8% / +0.7% / +0.7% (32, 81% won) | -8.0% / -9.0% / -10.1% (31, 42% won) | +1.7% / +0.6% / -0.6% (31, 61% won) |
| QQQ | +0.9% / +0.9% / +0.8% (32, 75% won) | -12.2% / -14.4% / -15.6% (29, 34% won) | -2.9% / -5.3% / -6.6% (29, 62% won) |
| SMH | +2.0% / +1.8% / +1.5% (23, 83% won) | +2.7% / -3.2% / -6.4% (17, 47% won) | +13.5% / +7.1% / +3.5% (17, 65% won) |
| XLK | +0.9% / +0.9% / +0.8% (29, 83% won) | -10.2% / -14.0% / -16.7% (14, 29% won) | -0.7% / -4.9% / -7.9% (14, 71% won) |

One contract cost $1,610 at the median (cheapest $328, dearest $5,860)

Skipped 25 signals (no price): SPY 2026-06-05, QQQ 2024-08-05, QQQ 2026-03-12, QQQ 2026-06-05, SMH 2024-04-18, SMH 2025-05-21, SMH 2025-11-18, SMH 2026-06-05, SMH 2026-07-17, SMH 2026-07-27, XLK 2024-02-20, XLK 2024-04-17, XLK 2024-06-24, XLK 2024-07-17, XLK 2024-07-25, XLK 2025-01-10, XLK 2025-05-21, XLK 2025-08-19, XLK 2025-11-18, XLK 2025-12-12, XLK 2026-01-20, XLK 2026-06-05, XLK 2026-07-17, XLK 2026-07-27, XLK 2026-10-30

SPY held from the first trade (2024-02-21) to 2026-11-27: +51.3%.

## Verdict (2026-11-29)

The cost bracket decides the whole period and nothing decides the last 3 months. At 1% a side, nearer what an
in-the-money SPY or QQQ call three weeks out costs to cross: all 91 trades +10.6% / +9.2% / +8.4%, SPY and QQQ
+7.8% / +6.6% / +5.9% (60); at no cost +12.7% / +11.3% / +10.4%. The last 3 months lose at every cost (10 trades:
-41% at 10%, -30% at 1%, -28% at none), and the stock rule itself lost there (-1.9% without its best two, 11 signals).
Median delta 0.68, median hold 5 calendar days. One contract cost $1,610 at the median and $328 at the cheapest, so
a $500 ledger could hold almost none of them.

Bar (written 2026-11-19): positive without its best two over the last 3 months and over the whole period, in rising
and falling months, and as an account ahead of SPY held. It fails on the last 3 months at every cost, so it stays an
observation and, as written before the run, is not run again. What it adds to the observation: the stock rule's
small edge does reach an in-the-money call when the quote is cheap (SPY, QQQ); the 10% charge used for thin
single-stock weeklies turns it negative, and a result that changes sign inside the bracket is a statement about cost.
