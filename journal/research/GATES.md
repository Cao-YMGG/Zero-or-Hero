# SUNDAY_TESTS 92: what the gates keep out

Descriptive (owner, 2026-12-10: "you seem to have bought nothing"). Cells: average / without the best one / without the best two, share above zero (trades), each rule's live exit on real option prices. A day is counted under the first filter that fails, in the order the bot checks them.

## 1. The rules' stored history, sorted by the gate

### spy_open_drive, a cent a leg

29 signals (SPY 0.5% above its open at 10:00) on 698 sessions to 2026-12-11: no signal on 96% of them.

| days | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| let through | +76% / +61% / +45%, 50% (18) | +1% / -100% / -100%, 33% (3) | +35% / -7% / -76%, 40% (5) | +92% / +72% / +50%, 54% (13) |
| event day | -100% / -100% / -100%, 0% (4) | -100% / -100% / -100%, 0% (4) | n/a (0) | -100% / -100% / -100%, 0% (4) |
| weekday | -12% / -88% / -96%, 25% (4) | -100% / +nan% / +nan%, 0% (1) | -82% / -91% / +nan%, 0% (2) | +59% / -100% / +nan%, 50% (2) |
| expiry week | -41% / -94% / -99%, 33% (3) | n/a (0) | n/a (0) | -41% / -94% / -99%, 33% (3) |

### spy_open_drive, 5% a side

29 signals (SPY 0.5% above its open at 10:00) on 698 sessions to 2026-12-11: no signal on 96% of them.

| days | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| let through | +72% / +58% / +45%, 50% (18) | +15% / -100% / -100%, 33% (3) | +37% / -8% / -77%, 40% (5) | +86% / +67% / +48%, 54% (13) |
| event day | -100% / -100% / -100%, 0% (4) | -100% / -100% / -100%, 0% (4) | n/a (0) | -100% / -100% / -100%, 0% (4) |
| weekday | -16% / -89% / -96%, 25% (4) | -100% / +nan% / +nan%, 0% (1) | -83% / -92% / +nan%, 0% (2) | +51% / -100% / +nan%, 50% (2) |
| expiry week | -46% / -94% / -99%, 33% (3) | n/a (0) | n/a (0) | -46% / -94% / -99%, 33% (3) |

### spy_open_drive_put, a cent a leg

32 signals (SPY 0.5% below its open at 10:00) on 698 sessions to 2026-12-11: no signal on 95% of them.

| days | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| let through | +9% / -18% / -43%, 39% (18) | +375% / +nan% / +nan%, 100% (1) | -60% / -91% / -96%, 17% (6) | +44% / +4% / -33%, 50% (12) |
| event day | -40% / -95% / -99%, 20% (5) | n/a (0) | -100% / -100% / +nan%, 0% (2) | +0% / -90% / -97%, 33% (3) |
| weekday | +172% / +91% / +nan%, 100% (2) | +91% / +nan% / +nan%, 100% (1) | n/a (0) | +172% / +91% / +nan%, 100% (2) |
| expiry week | -67% / -92% / -97%, 14% (7) | +79% / +nan% / +nan%, 100% (1) | -96% / -100% / +nan%, 0% (2) | -56% / -90% / -98%, 20% (5) |

### spy_open_drive_put, 5% a side

32 signals (SPY 0.5% below its open at 10:00) on 698 sessions to 2026-12-11: no signal on 95% of them.

| days | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| let through | -0% / -25% / -48%, 39% (18) | +333% / +nan% / +nan%, 100% (1) | -63% / -92% / -97%, 17% (6) | +31% / -5% / -38%, 50% (12) |
| event day | -45% / -95% / -99%, 20% (5) | n/a (0) | -100% / -100% / +nan%, 0% (2) | -9% / -90% / -97%, 33% (3) |
| weekday | +149% / +75% / +nan%, 100% (2) | +75% / +nan% / +nan%, 100% (1) | n/a (0) | +149% / +75% / +nan%, 100% (2) |
| expiry week | -58% / -92% / -97%, 14% (7) | +147% / +nan% / +nan%, 100% (1) | -96% / -100% / +nan%, 0% (2) | -43% / -90% / -98%, 20% (5) |

### stock_open_drive, 10% a side

NVDA or TSLA 0.8% above the open at 10:00, the 0.35-delta call held to the time exit; stored to 2026-11-09 (opengate.json), every weekday. The live rule takes Mondays and Wednesdays outside event days and expiry weeks, with real money only after an evening with SMH below its 20-day average.

| days | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| let through | +74% / +49% / +26%, 47% (34) | -40% / -54% / -66%, 29% (14) | +59% / +26% / +8%, 55% (20) | +95% / +34% / -29%, 36% (14) |
| let through, SMH below its average (real) | +158% / +117% / +78%, 63% (19) | -10% / -31% / -51%, 38% (8) | +173% / +100% / +61%, 88% (8) | +147% / +72% / -7%, 45% (11) |
| let through, SMH above it (shadow only) | -33% / -60% / -77%, 27% (15) | -81% / -97% / -99%, 17% (6) | -18% / -50% / -72%, 33% (12) | -94% / -97% / -100%, 0% (3) |
| event day | -80% / -94% / -96%, 5% (21) | -86% / -93% / -100%, 0% (6) | -65% / -93% / -96%, 10% (10) | -94% / -98% / -99%, 0% (11) |
| weekday | -18% / -27% / -35%, 28% (54) | +25% / -100% / -100%, 33% (3) | -26% / -37% / -45%, 26% (42) | +10% / -27% / -50%, 33% (12) |
| expiry week | +82% / -96% / -99%, 14% (7) | n/a (0) | +154% / -96% / -100%, 20% (5) | -97% / -99% / +nan%, 0% (2) |

### nvda_gapdown_put, 10% a side

Any NVDA gap down with the stock 0.1% under its open at 10:00, the 0.40-delta put, out at 3x or the time exit; stored to 2026-11-05 (gapdown.json). The rule has no weekday or event filter of its own, but the bot only trades a single stock on a day it has a same-day expiry (NVDA: Mondays, Wednesdays and Fridays since 2026-01-26, Fridays before). Beyond that its ledger is kept out by the price of the contract (item 90), a report window, an unfilled order or the pause after five losses in a row.

| days | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| a same-day expiry (the bot trades these) | +28% / +23% / +18%, 43% (42) | +105% / +91% / +73%, 67% (9) | +48% / +41% / +34%, 50% (30) | -20% / -43% / -69%, 25% (12) |
| a later expiry (kept out: no same-day contract) | -21% / -23% / -26%, 22% (89) | +32% / +4% / -22%, 43% (7) | -26% / -30% / -32%, 21% (63) | -8% / -16% / -23%, 27% (26) |

## 2. The live record: every shadow signal of the four ledgers and whether a real order went with it

| day | ledger | contract | shadow | real | why no real order |
|---|---|---|---|---|---|
| 2026-10-16 | nvda_gapdown_put | NVDA261016P00215000 | +48% | - | before the ledger started |
| 2026-10-19 | stock_open_drive | TSLA261019C00365000 | +230% | +259% ($+267) |  |
| 2026-10-26 | stock_open_drive | TSLA261026C00400000 | -100% | -100% ($-150) |  |
| 2026-10-30 | nvda_gapdown_put | NVDA261030P00207500 | +203% | +208% ($+191) |  |
| 2026-11-04 | spy_open_drive | SPY261104C00773000 | -100% | -100% ($-90) |  |
| 2026-11-04 | stock_open_drive | TSLA261104C00392500 | +58% | -99% ($-71) |  |
| 2026-11-09 | spy_open_drive | SPY261109C00753000 | +280% | - | the order was cancelled unfilled |
| 2026-11-09 | stock_open_drive | TSLA261109C00385000 | -91% | -95% ($-53) |  |
| 2026-11-11 | stock_open_drive | TSLA261111C00392500 | -96% | -95% ($-160) |  |
| 2026-11-20 | nvda_gapdown_put | NVDA261120P00141000 | +208% | - | the order was cancelled unfilled |
| 2026-11-23 | stock_open_drive | TSLA261123C00397500 | -98% | -99% ($-122) |  |
| 2026-11-24 | spy_open_drive | SPY261124C00724000 | -99% | -99% ($-172) |  |
| 2026-11-25 | stock_open_drive | NVDA261125C00149000 | -83% | - | the ledger was paused after five losses in a row |
| 2026-11-30 | stock_open_drive | NVDA261130C00150000 | +64% | - | the ledger was paused after five losses in a row |
| 2026-12-02 | nvda_gapdown_put | NVDA261202P00149000 | -97% | -99% ($-91) |  |
| 2026-12-04 | nvda_gapdown_put | NVDA261204P00138000 | -20% | -19% ($-25) |  |
| 2026-12-07 | nvda_gapdown_put | NVDA261207P00128000 | -94% | -96% ($-80) |  |
| 2026-12-11 | nvda_gapdown_put | NVDA261211P00124000 | -96% | -98% ($-102) |  |

39 sessions from 2026-10-19 to 2026-12-11. Shadow signals with a real order: -31% / -53% / -76%, 23% (13); without one: +103% / +59% / +10%, 80% (5). spy_open_drive_put has had no signal that passed its filters since it started on 2026-11-06 (first row above: 2026-10-16).
