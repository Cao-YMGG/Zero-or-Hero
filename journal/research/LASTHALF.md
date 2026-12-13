# SUNDAY_TESTS 93: the last half hour on SPY same-day options (real minute prices)

711 full SPY sessions, 2024-02-01 to 2026-12-11. At 15:30 (the close of the 15:30 bar) a signal names a side; the same-day option nearest the target delta on that side is bought there and sold at the close of the 15:55 bar. Months split on SPY's one-month return the evening before. Option cells: average / without the best one / without the best two, share above zero (trades).

## 1. The stock first: SPY from 15:30 to 15:55, signed the signal's way

| signal | all | last 3 months | rising months | falling months | to the close, all |
|---|---|---|---|---|---|
| previous close to 15:30, 0.3% | 47% right, -2.2 bp (473) | 33% right, -8.5 bp (48) | 50% right, -0.8 bp (307) | 43% right, -4.7 bp (166) | -2.3 bp |
| previous close to 15:30, 0.5% | 46% right, -2.2 bp (348) | 28% right, -10.3 bp (40) | 49% right, -0.5 bp (212) | 43% right, -4.9 bp (136) | -2.3 bp |
| previous close to 15:30, 0.8% | 45% right, -2.3 bp (208) | 23% right, -11.7 bp (22) | 46% right, -1.7 bp (106) | 44% right, -2.8 bp (102) | -1.7 bp |
| previous close to 15:30, its 20-day average | 46% right, -0.9 bp (284) | 30% right, -6.6 bp (30) | 46% right, -0.7 bp (179) | 47% right, -1.4 bp (105) | -0.4 bp |
| open to 15:30, 0.3% | 48% right, -1.0 bp (425) | 33% right, -7.0 bp (39) | 48% right, -1.2 bp (262) | 47% right, -0.8 bp (163) | -1.2 bp |
| open to 15:30, 0.5% | 43% right, -2.3 bp (272) | 33% right, -7.2 bp (24) | 41% right, -3.1 bp (160) | 47% right, -1.1 bp (112) | -2.0 bp |
| open to 15:30, 0.8% | 43% right, -1.2 bp (132) | 27% right, -4.7 bp (15) | 33% right, -3.5 bp (57) | 51% right, +0.6 bp (75) | +0.0 bp |
| open to 15:30, its 20-day average | 46% right, -0.5 bp (278) | 37% right, -2.7 bp (27) | 43% right, -1.6 bp (183) | 52% right, +1.7 bp (95) | -0.4 bp |
| previous close to 10:00, any | 50% right, -0.4 bp (710) | 41% right, -4.3 bp (64) | 52% right, +0.3 bp (493) | 46% right, -2.1 bp (217) | -0.3 bp |
| previous close to 10:00, 0.3% | 49% right, -0.9 bp (377) | 35% right, -5.4 bp (40) | 53% right, +0.6 bp (223) | 43% right, -3.1 bp (154) | -0.7 bp |
| previous close to 10:00, 0.5% | 47% right, -2.7 bp (244) | 21% right, -13.6 bp (24) | 52% right, -0.0 bp (128) | 41% right, -5.7 bp (116) | -2.6 bp |

For scale: SPY's average absolute move from 15:30 to 15:55 over these sessions is 13.1 bp, and its plain (unsigned by any signal) average is +0.3 bp.

## 2. The option nearest 0.35 delta, the trade price

| signal | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| previous close to 15:30, 0.3% | -14% / -15% / -17%, 27% (473) | -40% / -48% / -51%, 19% (48) | -7% / -9% / -11%, 30% (307) | -27% / -31% / -33%, 23% (166) |
| previous close to 15:30, 0.5% | -15% / -17% / -19%, 28% (348) | -53% / -57% / -60%, 15% (40) | -8% / -12% / -14%, 31% (212) | -26% / -30% / -32%, 24% (136) |
| previous close to 15:30, 0.8% | -22% / -25% / -27%, 27% (208) | -57% / -65% / -69%, 18% (22) | -16% / -22% / -27%, 29% (106) | -27% / -31% / -34%, 25% (102) |
| previous close to 15:30, its 20-day average | -15% / -17% / -19%, 28% (284) | -48% / -54% / -57%, 17% (30) | -15% / -18% / -21%, 28% (179) | -16% / -21% / -24%, 27% (105) |
| open to 15:30, 0.3% | -12% / -14% / -15%, 28% (425) | -44% / -52% / -56%, 15% (39) | -11% / -15% / -18%, 28% (262) | -12% / -15% / -18%, 28% (163) |
| open to 15:30, 0.5% | -19% / -21% / -23%, 25% (272) | -38% / -51% / -59%, 21% (24) | -23% / -28% / -31%, 23% (160) | -12% / -17% / -20%, 29% (112) |
| open to 15:30, 0.8% | -12% / -17% / -21%, 27% (132) | -36% / -58% / -71%, 20% (15) | -14% / -26% / -36%, 23% (57) | -10% / -15% / -19%, 31% (75) |
| open to 15:30, its 20-day average | -12% / -14% / -17%, 28% (278) | -33% / -44% / -50%, 22% (27) | -15% / -19% / -22%, 26% (183) | -6% / -11% / -15%, 31% (95) |
| previous close to 10:00, any | -0% / -2% / -3%, 31% (710) | -23% / -32% / -37%, 23% (64) | +3% / +1% / -1%, 32% (493) | -8% / -12% / -15%, 28% (217) |
| previous close to 10:00, 0.3% | -1% / -4% / -6%, 32% (377) | -31% / -45% / -50%, 22% (40) | +7% / +3% / -1%, 36% (223) | -13% / -18% / -22%, 26% (154) |
| previous close to 10:00, 0.5% | -9% / -13% / -15%, 29% (244) | -62% / -69% / -73%, 12% (24) | +3% / -4% / -9%, 34% (128) | -23% / -28% / -31%, 24% (116) |

## 2. The option nearest 0.35 delta, a cent a leg

| signal | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| previous close to 15:30, 0.3% | -21% / -23% / -24%, 26% (473) | -45% / -53% / -56%, 15% (48) | -15% / -17% / -19%, 29% (307) | -32% / -36% / -38%, 21% (166) |
| previous close to 15:30, 0.5% | -22% / -24% / -25%, 26% (348) | -58% / -62% / -65%, 10% (40) | -16% / -19% / -22%, 30% (212) | -31% / -35% / -37%, 21% (136) |
| previous close to 15:30, 0.8% | -28% / -30% / -33%, 25% (208) | -61% / -69% / -73%, 14% (22) | -24% / -29% / -33%, 28% (106) | -32% / -35% / -38%, 22% (102) |
| previous close to 15:30, its 20-day average | -22% / -24% / -26%, 26% (284) | -53% / -59% / -62%, 13% (30) | -23% / -26% / -29%, 28% (179) | -21% / -26% / -29%, 24% (105) |
| open to 15:30, 0.3% | -18% / -20% / -22%, 27% (425) | -48% / -56% / -61%, 15% (39) | -19% / -23% / -25%, 27% (262) | -17% / -20% / -24%, 26% (163) |
| open to 15:30, 0.5% | -25% / -27% / -29%, 24% (272) | -42% / -55% / -62%, 21% (24) | -30% / -34% / -38%, 22% (160) | -17% / -22% / -25%, 27% (112) |
| open to 15:30, 0.8% | -17% / -22% / -26%, 26% (132) | -40% / -61% / -74%, 20% (15) | -20% / -32% / -41%, 23% (57) | -14% / -19% / -22%, 28% (75) |
| open to 15:30, its 20-day average | -19% / -21% / -23%, 27% (278) | -37% / -48% / -55%, 22% (27) | -23% / -26% / -30%, 26% (183) | -11% / -16% / -19%, 28% (95) |
| previous close to 10:00, any | -9% / -10% / -12%, 29% (710) | -29% / -38% / -43%, 19% (64) | -7% / -9% / -10%, 31% (493) | -14% / -17% / -20%, 25% (217) |
| previous close to 10:00, 0.3% | -9% / -11% / -13%, 31% (377) | -36% / -51% / -55%, 18% (40) | -2% / -6% / -9%, 35% (223) | -18% / -23% / -27%, 23% (154) |
| previous close to 10:00, 0.5% | -16% / -19% / -22%, 28% (244) | -66% / -73% / -77%, 8% (24) | -6% / -12% / -16%, 34% (128) | -27% / -32% / -35%, 22% (116) |

## 2. The option nearest 0.35 delta, 5% of the price a side

| signal | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| previous close to 15:30, 0.3% | -25% / -26% / -27%, 26% (473) | -47% / -54% / -58%, 15% (48) | -18% / -21% / -22%, 28% (307) | -36% / -39% / -41%, 21% (166) |
| previous close to 15:30, 0.5% | -25% / -27% / -29%, 26% (348) | -59% / -63% / -66%, 10% (40) | -20% / -23% / -25%, 29% (212) | -34% / -38% / -40%, 21% (136) |
| previous close to 15:30, 0.8% | -31% / -34% / -36%, 24% (208) | -63% / -70% / -74%, 14% (22) | -27% / -32% / -36%, 26% (106) | -36% / -39% / -42%, 22% (102) |
| previous close to 15:30, its 20-day average | -26% / -27% / -29%, 26% (284) | -55% / -60% / -63%, 13% (30) | -26% / -29% / -31%, 27% (179) | -25% / -30% / -33%, 24% (105) |
| open to 15:30, 0.3% | -22% / -24% / -26%, 26% (425) | -51% / -58% / -62%, 15% (39) | -23% / -26% / -28%, 26% (262) | -22% / -25% / -28%, 26% (163) |
| open to 15:30, 0.5% | -28% / -31% / -33%, 24% (272) | -45% / -57% / -64%, 21% (24) | -33% / -37% / -40%, 22% (160) | -22% / -26% / -29%, 26% (112) |
| open to 15:30, 0.8% | -21% / -26% / -30%, 26% (132) | -44% / -63% / -75%, 20% (15) | -24% / -35% / -44%, 23% (57) | -20% / -24% / -27%, 28% (75) |
| open to 15:30, its 20-day average | -22% / -25% / -27%, 26% (278) | -40% / -51% / -56%, 22% (27) | -26% / -29% / -32%, 25% (183) | -16% / -21% / -24%, 27% (95) |
| previous close to 10:00, any | -13% / -14% / -15%, 28% (710) | -32% / -40% / -45%, 19% (64) | -10% / -12% / -14%, 30% (493) | -19% / -21% / -24%, 25% (217) |
| previous close to 10:00, 0.3% | -13% / -15% / -17%, 30% (377) | -39% / -52% / -57%, 18% (40) | -6% / -10% / -13%, 35% (223) | -23% / -27% / -31%, 23% (154) |
| previous close to 10:00, 0.5% | -20% / -23% / -25%, 28% (244) | -67% / -74% / -77%, 8% (24) | -10% / -16% / -20%, 33% (128) | -32% / -36% / -39%, 22% (116) |

## 2. The option nearest 0.50 delta, the trade price

| signal | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| previous close to 15:30, 0.3% | -10% / -12% / -13%, 33% (473) | -37% / -42% / -45%, 25% (48) | -5% / -7% / -9%, 35% (307) | -21% / -23% / -25%, 30% (166) |
| previous close to 15:30, 0.5% | -10% / -12% / -13%, 33% (348) | -48% / -52% / -55%, 20% (40) | -3% / -7% / -9%, 36% (212) | -20% / -22% / -25%, 29% (136) |
| previous close to 15:30, 0.8% | -16% / -18% / -20%, 33% (208) | -53% / -61% / -65%, 18% (22) | -11% / -16% / -18%, 37% (106) | -20% / -24% / -27%, 29% (102) |
| previous close to 15:30, its 20-day average | -10% / -12% / -13%, 35% (284) | -43% / -48% / -52%, 23% (30) | -10% / -13% / -15%, 35% (179) | -10% / -14% / -17%, 33% (105) |
| open to 15:30, 0.3% | -8% / -10% / -11%, 33% (425) | -41% / -46% / -51%, 18% (39) | -8% / -10% / -12%, 33% (262) | -9% / -12% / -14%, 33% (163) |
| open to 15:30, 0.5% | -13% / -15% / -17%, 30% (272) | -36% / -45% / -52%, 25% (24) | -16% / -20% / -23%, 28% (160) | -9% / -12% / -15%, 34% (112) |
| open to 15:30, 0.8% | -7% / -12% / -16%, 34% (132) | -36% / -52% / -64%, 20% (15) | -8% / -20% / -30%, 30% (57) | -6% / -10% / -14%, 37% (75) |
| open to 15:30, its 20-day average | -8% / -10% / -12%, 33% (278) | -30% / -38% / -44%, 26% (27) | -11% / -14% / -17%, 31% (183) | -2% / -6% / -9%, 37% (95) |
| previous close to 10:00, any | -1% / -2% / -3%, 37% (710) | -23% / -28% / -31%, 30% (64) | +1% / -0% / -1%, 38% (493) | -6% / -8% / -10%, 35% (217) |
| previous close to 10:00, 0.3% | -1% / -3% / -4%, 37% (377) | -29% / -38% / -42%, 30% (40) | +5% / +3% / +0%, 41% (223) | -10% / -13% / -16%, 32% (154) |
| previous close to 10:00, 0.5% | -7% / -9% / -11%, 33% (244) | -55% / -63% / -66%, 17% (24) | +3% / -2% / -5%, 37% (128) | -17% / -20% / -23%, 29% (116) |

## 2. The option nearest 0.50 delta, a cent a leg

| signal | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| previous close to 15:30, 0.3% | -14% / -16% / -17%, 32% (473) | -40% / -44% / -48%, 23% (48) | -9% / -11% / -13%, 34% (307) | -24% / -26% / -28%, 28% (166) |
| previous close to 15:30, 0.5% | -14% / -15% / -17%, 32% (348) | -50% / -54% / -57%, 18% (40) | -8% / -11% / -13%, 35% (212) | -23% / -25% / -28%, 27% (136) |
| previous close to 15:30, 0.8% | -19% / -21% / -23%, 31% (208) | -55% / -63% / -67%, 14% (22) | -15% / -19% / -22%, 35% (106) | -23% / -26% / -29%, 27% (102) |
| previous close to 15:30, its 20-day average | -14% / -16% / -17%, 33% (284) | -45% / -51% / -54%, 20% (30) | -14% / -17% / -19%, 34% (179) | -13% / -17% / -20%, 31% (105) |
| open to 15:30, 0.3% | -12% / -14% / -15%, 32% (425) | -43% / -49% / -53%, 18% (39) | -12% / -15% / -17%, 32% (262) | -12% / -14% / -17%, 32% (163) |
| open to 15:30, 0.5% | -16% / -19% / -21%, 29% (272) | -38% / -47% / -54%, 25% (24) | -20% / -24% / -27%, 26% (160) | -12% / -15% / -17%, 33% (112) |
| open to 15:30, 0.8% | -9% / -15% / -18%, 33% (132) | -38% / -53% / -66%, 20% (15) | -11% / -23% / -33%, 28% (57) | -8% / -12% / -16%, 37% (75) |
| open to 15:30, its 20-day average | -11% / -14% / -16%, 32% (278) | -32% / -40% / -46%, 26% (27) | -15% / -18% / -21%, 30% (183) | -5% / -9% / -12%, 36% (95) |
| previous close to 10:00, any | -6% / -7% / -7%, 35% (710) | -26% / -31% / -34%, 28% (64) | -4% / -5% / -6%, 36% (493) | -9% / -11% / -13%, 33% (217) |
| previous close to 10:00, 0.3% | -5% / -7% / -8%, 36% (377) | -31% / -40% / -45%, 28% (40) | +0% / -2% / -4%, 39% (223) | -13% / -16% / -19%, 31% (154) |
| previous close to 10:00, 0.5% | -10% / -12% / -14%, 32% (244) | -58% / -65% / -68%, 12% (24) | -1% / -6% / -9%, 37% (128) | -20% / -23% / -26%, 28% (116) |

## 2. The option nearest 0.50 delta, 5% of the price a side

| signal | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| previous close to 15:30, 0.3% | -19% / -21% / -22%, 30% (473) | -44% / -48% / -51%, 19% (48) | -14% / -17% / -18%, 32% (307) | -29% / -31% / -32%, 27% (166) |
| previous close to 15:30, 0.5% | -19% / -21% / -22%, 30% (348) | -53% / -57% / -59%, 12% (40) | -13% / -16% / -18%, 33% (212) | -28% / -30% / -32%, 26% (136) |
| previous close to 15:30, 0.8% | -24% / -26% / -28%, 29% (208) | -58% / -65% / -69%, 9% (22) | -20% / -24% / -27%, 31% (106) | -28% / -31% / -34%, 26% (102) |
| previous close to 15:30, its 20-day average | -19% / -21% / -22%, 31% (284) | -49% / -53% / -57%, 13% (30) | -19% / -22% / -24%, 32% (179) | -19% / -22% / -25%, 30% (105) |
| open to 15:30, 0.3% | -17% / -19% / -20%, 30% (425) | -47% / -52% / -56%, 15% (39) | -17% / -20% / -21%, 30% (262) | -18% / -20% / -22%, 29% (163) |
| open to 15:30, 0.5% | -22% / -24% / -26%, 27% (272) | -42% / -51% / -57%, 21% (24) | -24% / -28% / -31%, 24% (160) | -18% / -21% / -23%, 30% (112) |
| open to 15:30, 0.8% | -16% / -20% / -24%, 31% (132) | -43% / -57% / -68%, 20% (15) | -17% / -28% / -37%, 26% (57) | -15% / -19% / -22%, 35% (75) |
| open to 15:30, its 20-day average | -17% / -19% / -21%, 29% (278) | -37% / -44% / -50%, 22% (27) | -20% / -23% / -26%, 28% (183) | -12% / -15% / -18%, 33% (95) |
| previous close to 10:00, any | -11% / -12% / -13%, 33% (710) | -30% / -35% / -38%, 23% (64) | -9% / -11% / -12%, 34% (493) | -15% / -17% / -19%, 31% (217) |
| previous close to 10:00, 0.3% | -11% / -13% / -14%, 35% (377) | -36% / -44% / -48%, 22% (40) | -6% / -8% / -10%, 38% (223) | -19% / -22% / -24%, 30% (154) |
| previous close to 10:00, 0.5% | -16% / -18% / -19%, 31% (244) | -60% / -67% / -70%, 4% (24) | -7% / -11% / -14%, 35% (128) | -25% / -28% / -31%, 26% (116) |

The 0.35-delta contract cost a median $0.30 at 15:30 (so a cent a leg is 6.7% of it a round trip); 0 of 1422 legs had no print in 15:55-15:58 and were sold at their last print before it.

## 3. The cuts written beforehand (stock move; option at 0.35 delta, a cent a leg)

**previous close to 15:30, 0.5%**

| days | stock | option |
|---|---|---|
| first half hour's range: lowest third | 47% right, -1.0 bp (78) | -13% / -19% / -26%, 27% (78) |
| first half hour's range: middle third | 42% right, -2.8 bp (113) | -34% / -37% / -39%, 26% (113) |
| first half hour's range: highest third | 48% right, -2.4 bp (157) | -18% / -22% / -25%, 26% (157) |
| event day (FOMC, CPI, jobs) | 41% right, -0.6 bp (54) | -23% / -33% / -39%, 30% (54) |
| no event | 47% right, -2.5 bp (294) | -22% / -24% / -26%, 26% (294) |
| SMH below its 20-day average the evening before | 44% right, -3.1 bp (158) | -29% / -32% / -34%, 23% (158) |
| SMH above it | 48% right, -1.5 bp (190) | -16% / -20% / -23%, 29% (190) |

**previous close to 10:00, any**

| days | stock | option |
|---|---|---|
| first half hour's range: lowest third | 53% right, +0.2 bp (236) | -8% / -11% / -14%, 30% (236) |
| first half hour's range: middle third | 48% right, -0.5 bp (237) | -10% / -15% / -18%, 30% (237) |
| first half hour's range: highest third | 51% right, -0.9 bp (237) | -8% / -11% / -14%, 27% (237) |
| event day (FOMC, CPI, jobs) | 52% right, +3.7 bp (86) | -6% / -13% / -19%, 31% (86) |
| no event | 50% right, -0.9 bp (624) | -9% / -11% / -12%, 29% (624) |
| SMH below its 20-day average the evening before | 51% right, +0.2 bp (259) | -8% / -11% / -13%, 29% (259) |
| SMH above it | 50% right, -0.7 bp (451) | -9% / -12% / -14%, 29% (451) |

Both agree (previous close to 10:00 and to 15:30 the same way, the latter 0.5% or more): 49% right, -1.8 bp (301); option -21% / -23% / -25%, 27% (301).

## 4. As an account ($500, one contract nearest 0.35 delta for up to half the ledger)

| signal | cost | trades (skipped) | end | worst fall |
|---|---|---|---|---|
| previous close to 15:30, 0.5% | a cent a leg | 139 (209) | $11 | -98% |
| previous close to 15:30, 0.5% | 5% of the price a side | 93 (255) | $13 | -97% |
| open to 15:30, 0.5% | a cent a leg | 26 (246) | $12 | -98% |
| open to 15:30, 0.5% | 5% of the price a side | 24 (248) | $14 | -97% |
| previous close to 10:00, any | a cent a leg | 464 (246) | $13 | -99% |
| previous close to 10:00, any | 5% of the price a side | 328 (382) | $6 | -100% |

SPY held over the same span (price only): +46%.

## 5. The bar (written 2026-12-11 before the run)

A shadow challenger only if the option result at a cent a leg without its best two is above zero in rising months, in falling months and over the last 3 months, with 60 or more trades.

- previous close to 15:30, 0.3%, 0.35 delta: 473 trades; without the best two: last 3 months -56%, rising -19%, falling -38%. Fails.
- previous close to 15:30, 0.5%, 0.35 delta: 348 trades; without the best two: last 3 months -65%, rising -22%, falling -37%. Fails.
- previous close to 15:30, 0.8%, 0.35 delta: 208 trades; without the best two: last 3 months -73%, rising -33%, falling -38%. Fails.
- previous close to 15:30, its 20-day average, 0.35 delta: 284 trades; without the best two: last 3 months -62%, rising -29%, falling -29%. Fails.
- open to 15:30, 0.3%, 0.35 delta: 425 trades; without the best two: last 3 months -61%, rising -25%, falling -24%. Fails.
- open to 15:30, 0.5%, 0.35 delta: 272 trades; without the best two: last 3 months -62%, rising -38%, falling -25%. Fails.
- open to 15:30, 0.8%, 0.35 delta: 132 trades; without the best two: last 3 months -74%, rising -41%, falling -22%. Fails.
- open to 15:30, its 20-day average, 0.35 delta: 278 trades; without the best two: last 3 months -55%, rising -30%, falling -19%. Fails.
- previous close to 10:00, any, 0.35 delta: 710 trades; without the best two: last 3 months -43%, rising -10%, falling -20%. Fails.
- previous close to 10:00, 0.3%, 0.35 delta: 377 trades; without the best two: last 3 months -55%, rising -9%, falling -27%. Fails.
- previous close to 10:00, 0.5%, 0.35 delta: 244 trades; without the best two: last 3 months -77%, rising -16%, falling -35%. Fails.
- previous close to 15:30, 0.3%, 0.50 delta: 473 trades; without the best two: last 3 months -48%, rising -13%, falling -28%. Fails.
- previous close to 15:30, 0.5%, 0.50 delta: 348 trades; without the best two: last 3 months -57%, rising -13%, falling -28%. Fails.
- previous close to 15:30, 0.8%, 0.50 delta: 208 trades; without the best two: last 3 months -67%, rising -22%, falling -29%. Fails.
- previous close to 15:30, its 20-day average, 0.50 delta: 284 trades; without the best two: last 3 months -54%, rising -19%, falling -20%. Fails.
- open to 15:30, 0.3%, 0.50 delta: 425 trades; without the best two: last 3 months -53%, rising -17%, falling -17%. Fails.
- open to 15:30, 0.5%, 0.50 delta: 272 trades; without the best two: last 3 months -54%, rising -27%, falling -17%. Fails.
- open to 15:30, 0.8%, 0.50 delta: 132 trades; without the best two: last 3 months -66%, rising -33%, falling -16%. Fails.
- open to 15:30, its 20-day average, 0.50 delta: 278 trades; without the best two: last 3 months -46%, rising -21%, falling -12%. Fails.
- previous close to 10:00, any, 0.50 delta: 710 trades; without the best two: last 3 months -34%, rising -6%, falling -13%. Fails.
- previous close to 10:00, 0.3%, 0.50 delta: 377 trades; without the best two: last 3 months -45%, rising -4%, falling -19%. Fails.
- previous close to 10:00, 0.5%, 0.50 delta: 244 trades; without the best two: last 3 months -68%, rising -9%, falling -26%. Fails.

0 of 22 signal-and-delta pairs pass.

## 6. Seen on the side, after the run: the other side of the same signals

Not part of the bar and not a result: these rows were looked at only because the stock table came out below 50%. The option on the side against the signal, a cent a leg.

| signal against | delta | all | last 3 months | rising months | falling months |
|---|---|---|---|---|---|
| previous close to 15:30, 0.5% | 0.35 | +9% / +6% / +3%, 32% (348) | +48% / +36% / +29%, 48% (40) | +4% / -1% / -5%, 29% (212) | +16% / +11% / +8%, 38% (136) |
| previous close to 15:30, 0.5% | 0.50 | +8% / +6% / +4%, 38% (348) | +49% / +42% / +34%, 60% (40) | +3% / -1% / -4%, 34% (212) | +17% / +14% / +11%, 44% (136) |
| open to 15:30, 0.5% | 0.35 | +15% / +11% / +8%, 32% (272) | +47% / +26% / +12%, 42% (24) | +21% / +15% / +9%, 33% (160) | +6% / +0% / -5%, 31% (112) |
| open to 15:30, 0.5% | 0.50 | +13% / +10% / +8%, 38% (272) | +47% / +34% / +21%, 50% (24) | +17% / +12% / +8%, 36% (160) | +7% / +4% / +0%, 39% (112) |
| previous close to 10:00, 0.5% | 0.35 | +8% / +4% / +0%, 36% (244) | +61% / +50% / +38%, 58% (24) | -1% / -8% / -15%, 30% (128) | +17% / +13% / +9%, 41% (116) |
| previous close to 10:00, 0.5% | 0.50 | +9% / +5% / +3%, 41% (244) | +64% / +53% / +43%, 71% (24) | -1% / -7% / -11%, 35% (128) | +19% / +16% / +13%, 48% (116) |

By year, SPY's signed 15:30-15:55 move after 0.5% from the previous close: 2024 52% right, -0.8 bp (96); 2025 45% right, -2.2 bp (122); 2026 43% right, -3.3 bp (130).
