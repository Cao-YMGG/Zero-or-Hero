# SUNDAY_TESTS 99: the ledger a one-contract rule needs

Stored trades on real option prices (entryminute.json, opengate.json, gapdown.json), each rule's live exit, every stored signal whether a $500 ledger could afford it or not; the filters that keep a live ledger out on some days are not applied. f* is the fraction of the ledger that maximises the average log growth a trade; past the second fraction growth is negative. Months split on SPY's one-month return the evening before.

## spy_open_drive and its put twin, 10:00, a cent a leg (60 trades, 2024-03-14 to 2026-11-27)

| | all | rising months | falling months |
|---|---|---|---|
| trades | 60 | 17 | 43 |
| average a trade / without the best three | +20% / +3% | -15% / -54% | +34% / +11% |
| trades that lost 90% or more | 37% | 35% | 37% |
| f* (growth turns negative at) | 13.7% (28.2%) | 0 | 21.8% (44.5%) |
| f* without the best three | 2.6% (5.3%) | 0 | 8.9% (18.1%) |
| median contract | $126 | $99 | $139 |

One median contract is 25% of a $500 ledger and 53% of the $238 this ledger held on 2026-12-24. At f* (13.7%) one contract needs a ledger of $920, at half of f* $1,839; without the best three (f* 2.6%) $4,846 and $9,692.

| ledger at the start | end | worst fall | trades taken / skipped |
|---|---|---|---|
| $500 | $105 (-79%) | -79% | 7 / 53 |
| $1,000 | $145 (-85%) | -86% | 11 / 49 |
| $2,000 | $5,330 (+167%) | -51% | 60 / 0 |
| $5,000 | $8,330 (+67%) | -20% | 60 / 0 |

## spy_open_drive and its put twin, 10:00, 10% a side (60 trades, 2024-03-14 to 2026-11-27)

| | all | rising months | falling months |
|---|---|---|---|
| trades | 60 | 17 | 43 |
| average a trade / without the best three | -6% / -22% | -47% / -78% | +10% / -11% |
| trades that lost 90% or more | 47% | 47% | 46% |
| f* (growth turns negative at) | 0 | 0 | 6.4% (13.1%) |
| f* without the best three | 0 | 0 | 0 |
| median contract | $138 | $108 | $152 |

One median contract is 28% of a $500 ledger and 58% of the $238 this ledger held on 2026-12-24.

| ledger at the start | end | worst fall | trades taken / skipped |
|---|---|---|---|
| $500 | $149 (-70%) | -70% | 3 / 57 |
| $1,000 | $92 (-91%) | -91% | 10 / 50 |
| $2,000 | $232 (-88%) | -92% | 33 / 27 |
| $5,000 | $6,211 (+24%) | -30% | 60 / 0 |

## stock_open_drive (NVDA, TSLA calls), 10% a side (116 trades, 2024-02-09 to 2026-11-09)

| | all | rising months | falling months |
|---|---|---|---|
| trades | 116 | 77 | 39 |
| average a trade / without the best three | +4% / -21% | +3% / -28% | +6% / -52% |
| trades that lost 90% or more | 53% | 51% | 59% |
| f* (growth turns negative at) | 0.9% (1.9%) | 0.7% (1.5%) | 1.2% (2.5%) |
| f* without the best three | 0 | 0 | 0 |
| median contract | $137 | $132 | $158 |

One median contract is 27% of a $500 ledger and 65% of the $211 this ledger held on 2026-12-24. At f* (0.9%) one contract needs a ledger of $15,217, at half of f* $30,433.

| ledger at the start | end | worst fall | trades taken / skipped |
|---|---|---|---|
| $500 | $51 (-90%) | -90% | 7 / 109 |
| $1,000 | $29 (-97%) | -97% | 11 / 105 |
| $2,000 | $66 (-97%) | -98% | 47 / 69 |
| $5,000 | $6,152 (+23%) | -58% | 116 / 0 |

## nvda_gapdown_put, 10% a side (131 trades, 2024-02-15 to 2026-11-05)

| | all | rising months | falling months |
|---|---|---|---|
| trades | 131 | 93 | 38 |
| average a trade / without the best three | -5% / -10% | -2% / -10% | -12% / -31% |
| trades that lost 90% or more | 12% | 10% | 18% |
| f* (growth turns negative at) | 0 | 0 | 0 |
| f* without the best three | 0 | 0 | 0 |
| median contract | $180 | $189 | $160 |

One median contract is 36% of a $500 ledger and 58% of the $310 this ledger held on 2026-12-24.

| ledger at the start | end | worst fall | trades taken / skipped |
|---|---|---|---|
| $500 | $448 (-10%) | -89% | 39 / 92 |
| $1,000 | $445 (-55%) | -95% | 73 / 58 |
| $2,000 | $438 (-78%) | -96% | 84 / 47 |
| $5,000 | $87 (-98%) | -98% | 81 / 50 |

## The bar (written 2026-12-27 before the run with the month split)

A larger paper ledger is proposed to the owner only if some set, at the cost that fits its contract (a cent a leg for SPY, 10% a side for the single stocks), has f* above zero without its best three in rising months and in falling months.

- spy_open_drive and its put twin, 10:00, a cent a leg (the cost that fits): without the best three, rising months f* 0.0%, falling months f* 8.9%.
- spy_open_drive and its put twin, 10:00, 10% a side (not the cost that fits this contract; shown for the bracket): without the best three, rising months f* 0.0%, falling months f* 0.0%.
- stock_open_drive (NVDA, TSLA calls), 10% a side (the cost that fits): without the best three, rising months f* 0.0%, falling months f* 0.0%.
- nvda_gapdown_put, 10% a side (the cost that fits): without the best three, rising months f* 0.0%, falling months f* 0.0%.

Not met by any set: no proposal, the base stays $500, and no variant meets A3 of item 98 on these trades.
