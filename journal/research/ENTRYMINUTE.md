# SUNDAY_TESTS 88: the open-drive entry minute on SPY (real option prices)

Every SPY session 2024-02-01 to 2026-11-27; contract nearest 0.35 delta at the entry minute; live exits (call all out at 3x, put trail; both else 15:30). Cells: average / without the best one / without the best three, win rate (trades). Months split on SPY's one-month return at the evening before.

## Cost: 10% of the price a side

| entry (move needed) | all | last 3 months | rising months | falling months | hold to 15:30, all |
|---|---|---|---|---|---|
| 09:35 (0.25%) | +25% / -8% / -19%, 47% win (45) | +238% / +27% / -61%, 57% win (7) | -40% / -51% / -69%, 33% win (15) | +58% / +8% / -8%, 53% win (30) | +24% / -9% / -34%, 33% win (45) |
| 09:45 (0.35%) | -29% / -35% / -44%, 27% win (62) | -6% / -41% / -96%, 27% win (11) | -27% / -39% / -61%, 32% win (22) | -30% / -40% / -53%, 25% win (40) | -26% / -41% / -58%, 19% win (62) |
| 10:00 (0.50%) | -6% / -12% / -22%, 40% win (60) | +1% / -31% / -78%, 40% win (10) | -47% / -63% / -78%, 24% win (17) | +10% / +2% / -11%, 47% win (43) | -6% / -19% / -37%, 30% win (60) |

| entry, by side | calls | puts |
|---|---|---|
| 09:35 | +18% / +4% / -25%, 53% win (17) | +30% / -24% / -42%, 43% win (28) |
| 09:45 | -28% / -37% / -56%, 28% win (29) | -30% / -42% / -57%, 27% win (33) |
| 10:00 | +8% / -2% / -22%, 41% win (27) | -17% / -29% / -45%, 39% win (33) |

## Cost: a cent a leg

| entry (move needed) | all | last 3 months | rising months | falling months | hold to 15:30, all |
|---|---|---|---|---|---|
| 09:35 (0.25%) | +56% / +16% / +4%, 51% win (45) | +299% / +41% / -52%, 57% win (7) | -16% / -32% / -52%, 40% win (15) | +93% / +32% / +15%, 57% win (30) | +50% / +10% / -21%, 33% win (45) |
| 09:45 (0.35%) | +0% / -7% / -15%, 37% win (62) | +35% / -4% / -59%, 36% win (11) | -13% / -24% / -47%, 41% win (22) | +7% / -4% / -16%, 35% win (40) | -11% / -29% / -50%, 23% win (62) |
| 10:00 (0.50%) | +20% / +14% / +3%, 52% win (60) | +15% / -25% / -73%, 40% win (10) | -15% / -29% / -54%, 35% win (17) | +34% / +26% / +11%, 58% win (43) | +13% / -2% / -24%, 32% win (60) |

| entry, by side | calls | puts |
|---|---|---|
| 09:35 | +42% / +30% / +6%, 53% win (17) | +65% / -1% / -22%, 50% win (28) |
| 09:45 | +15% / +8% / -8%, 38% win (29) | -13% / -27% / -44%, 36% win (33) |
| 10:00 | +36% / +24% / +1%, 44% win (27) | +7% / -4% / -17%, 58% win (33) |

## As an account (one contract nearest 0.35 delta for up to half the ledger, $500 start, as the live ledger buys)

| entry | cost | trades taken (skipped: over half the ledger) | end | worst fall |
|---|---|---|---|---|
| 09:35 | 10pct | 13 (32) | $135 | -73% |
| 09:35 | cent | 37 (8) | $255 | -79% |
| 09:45 | 10pct | 5 (57) | $125 | -75% |
| 09:45 | cent | 15 (47) | $121 | -76% |
| 10:00 | 10pct | 3 (57) | $149 | -70% |
| 10:00 | cent | 7 (53) | $105 | -79% |

## The bar (written 2026-12-01 before the run)

- 09:35: 45 trades; beats 10:00 without the best three in rising months at both costs: True; in falling months: True. Verdict: fails: an observation.
- 09:45: 62 trades; beats 10:00 without the best three in rising months at both costs: True; in falling months: False. Verdict: fails: an observation.
