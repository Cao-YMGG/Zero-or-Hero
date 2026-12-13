# SUNDAY_TESTS 94: the band entry and the VWAP stop against the fixed 0.5% (real option prices)

698 full SPY sessions to 2026-12-11 (every weekday; the live filters for event days, Fridays and expiry weeks are not applied to either side). The band at a half-hour mark: max(open, prior close) x (1 + m) above, min(open, prior close) x (1 - m) below, m the average absolute move from the open to that mark over the 14 sessions before (median m at 10:00: 0.17%). The contract is the same-day option nearest 0.35 delta at the entry minute. Cells: average / without the best one / without the best two, share above zero (trades). Months split on SPY's one-month return the evening before.

## 1. The stock first: SPY from the entry to 15:45, signed the trade's way

| entry | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| ours: 0.5% from the open at 10:00 | 49% right, +0.14% (61) | 36% right, -0.28% (11) | 41% right, -0.15% (17) | 52% right, +0.26% (44) |
| the band at 10:00 | 48% right, +0.04% (172) | 53% right, +0.19% (19) | 48% right, -0.00% (105) | 48% right, +0.12% (67) |
| both (same day, same side) | 56% right, +0.34% (39) | 57% right, +0.45% (7) | 50% right, -0.14% (12) | 59% right, +0.56% (27) |
| ours only | 36% right, -0.22% (22) | 0% right, -1.56% (4) | 20% right, -0.19% (5) | 41% right, -0.22% (17) |
| the band only | 45% right, -0.04% (133) | 50% right, +0.03% (12) | 47% right, +0.01% (93) | 40% right, -0.18% (40) |
| the band's first later breakout (10:30 to 14:00) | 57% right, +0.04% (225) | 63% right, +0.27% (19) | 53% right, -0.01% (158) | 67% right, +0.14% (67) |

## 2. Entries, live exit, the trade price

| entry | all | last 3 months | rising months | falling months | hold to 15:45, all |
|---|---|---|---|---|---|
| ours: 0.5% from the open at 10:00 | +12% / +4% / -2%, 36% (61) | +5% / -32% / -58%, 36% (11) | -42% / -57% / -75%, 18% (17) | +33% / +23% / +14%, 43% (44) | +14% / -1% / -14%, 31% (61) |
| the band at 10:00 | +0% / -4% / -8%, 33% (172) | +43% / +24% / +8%, 47% (19) | +1% / -6% / -12%, 32% (105) | -1% / -8% / -14%, 33% (67) | +14% / +9% / +3%, 30% (172) |
| both (same day, same side) | +26% / +14% / +4%, 41% (39) | +65% / +13% / -24%, 57% (7) | -44% / -66% / -83%, 17% (12) | +57% / +41% / +27%, 52% (27) | +52% / +30% / +9%, 36% (39) |
| ours only | -12% / -29% / -46%, 27% (22) | -99% / -99% / -100%, 0% (4) | -37% / -97% / -98%, 20% (5) | -5% / -27% / -49%, 29% (17) | -54% / -63% / -71%, 23% (22) |
| the band only | -7% / -13% / -18%, 30% (133) | +30% / +5% / -18%, 42% (12) | +7% / -1% / -8%, 34% (93) | -40% / -47% / -54%, 20% (40) | +3% / -4% / -12%, 28% (133) |
| the band's first later breakout (10:30 to 14:00) | -13% / -14% / -16%, 34% (225) | +4% / -18% / -32%, 32% (19) | -15% / -17% / -18%, 35% (158) | -6% / -13% / -18%, 31% (67) | -15% / -18% / -21%, 29% (225) |

## 2. Entries, live exit, a cent a leg

| entry | all | last 3 months | rising months | falling months | hold to 15:45, all |
|---|---|---|---|---|---|
| ours: 0.5% from the open at 10:00 | +11% / +3% / -3%, 36% (61) | +4% / -33% / -59%, 36% (11) | -43% / -59% / -76%, 18% (17) | +32% / +21% / +13%, 43% (44) | +13% / -2% / -16%, 31% (61) |
| the band at 10:00 | -2% / -6% / -10%, 33% (172) | +41% / +22% / +6%, 47% (19) | -1% / -8% / -14%, 32% (105) | -3% / -10% / -16%, 33% (67) | +12% / +6% / +1%, 30% (172) |
| both (same day, same side) | +24% / +12% / +3%, 41% (39) | +64% / +12% / -26%, 57% (7) | -45% / -68% / -85%, 17% (12) | +55% / +39% / +26%, 52% (27) | +50% / +28% / +7%, 36% (39) |
| ours only | -14% / -30% / -47%, 27% (22) | -100% / -100% / -100%, 0% (4) | -39% / -98% / -99%, 20% (5) | -6% / -28% / -50%, 29% (17) | -55% / -64% / -72%, 23% (22) |
| the band only | -9% / -15% / -20%, 30% (133) | +27% / +2% / -21%, 42% (12) | +5% / -3% / -10%, 34% (93) | -42% / -49% / -56%, 20% (40) | +1% / -7% / -14%, 28% (133) |
| the band's first later breakout (10:30 to 14:00) | -15% / -17% / -18%, 33% (225) | +15% / -6% / -25%, 32% (19) | -16% / -18% / -20%, 35% (158) | -11% / -17% / -22%, 30% (67) | -17% / -21% / -24%, 29% (225) |

## 2. Entries, live exit, 5% of the price a side

| entry | all | last 3 months | rising months | falling months | hold to 15:45, all |
|---|---|---|---|---|---|
| ours: 0.5% from the open at 10:00 | +6% / -1% / -7%, 36% (61) | +9% / -23% / -53%, 36% (11) | -44% / -60% / -78%, 18% (17) | +25% / +16% / +8%, 43% (44) | +3% / -10% / -23%, 31% (61) |
| the band at 10:00 | -8% / -12% / -16%, 32% (172) | +38% / +22% / +7%, 47% (19) | -8% / -14% / -20%, 31% (105) | -8% / -15% / -20%, 33% (67) | +3% / -2% / -8%, 30% (172) |
| both (same day, same side) | +20% / +9% / +0%, 41% (39) | +71% / +28% / -15%, 57% (7) | -48% / -70% / -85%, 17% (12) | +50% / +35% / +23%, 52% (27) | +38% / +17% / -2%, 36% (39) |
| ours only | -18% / -34% / -49%, 27% (22) | -100% / -100% / -100%, 0% (4) | -36% / -98% / -99%, 20% (5) | -13% / -33% / -53%, 29% (17) | -58% / -67% / -74%, 23% (22) |
| the band only | -16% / -21% / -26%, 29% (133) | +19% / -4% / -26%, 42% (12) | -3% / -10% / -16%, 33% (93) | -48% / -55% / -63%, 20% (40) | -7% / -14% / -21%, 28% (133) |
| the band's first later breakout (10:30 to 14:00) | -23% / -25% / -26%, 31% (225) | +7% / -12% / -29%, 32% (19) | -26% / -28% / -30%, 31% (158) | -15% / -21% / -25%, 30% (67) | -23% / -26% / -29%, 28% (225) |

## 3. Exits on our entry, a cent a leg

| exit | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| hold to 15:45 | +13% / -2% / -16%, 31% (61) | +52% / -33% / -68%, 27% (11) | -49% / -80% / -89%, 12% (17) | +36% / +16% / -2%, 39% (44) |
| live (call: all out at 3x; put: trail from 3x, 40% giveback) | +11% / +3% / -3%, 36% (61) | +4% / -33% / -59%, 36% (11) | -43% / -59% / -76%, 18% (17) | +32% / +21% / +13%, 43% (44) |
| out when back through VWAP (half-hour checks) | -14% / -29% / -37%, 16% (61) | +58% / -27% / -62%, 18% (11) | -23% / -53% / -60%, 12% (17) | -10% / -31% / -39%, 18% (44) |
| out when back through the band or VWAP (the paper's stop) | -4% / -20% / -28%, 21% (61) | +59% / -25% / -60%, 18% (11) | -13% / -43% / -47%, 18% (17) | -1% / -22% / -29%, 23% (44) |
| live, plus the VWAP stop | -5% / -12% / -18%, 21% (61) | +12% / -24% / -49%, 27% (11) | -20% / -34% / -49%, 18% (17) | +0% / -8% / -17%, 23% (44) |

## 3. Exits on our entry, 5% of the price a side

| exit | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| hold to 15:45 | +3% / -10% / -23%, 31% (61) | +39% / -38% / -71%, 27% (11) | -53% / -82% / -90%, 12% (17) | +24% / +6% / -11%, 39% (44) |
| live (call: all out at 3x; put: trail from 3x, 40% giveback) | +6% / -1% / -7%, 36% (61) | +9% / -23% / -53%, 36% (11) | -44% / -60% / -78%, 18% (17) | +25% / +16% / +8%, 43% (44) |
| out when back through VWAP (half-hour checks) | -21% / -34% / -42%, 16% (61) | +44% / -32% / -64%, 18% (11) | -29% / -57% / -63%, 12% (17) | -17% / -37% / -43%, 18% (44) |
| out when back through the band or VWAP (the paper's stop) | -12% / -26% / -33%, 20% (61) | +45% / -31% / -63%, 18% (11) | -20% / -47% / -50%, 18% (17) | -9% / -28% / -35%, 20% (44) |
| live, plus the VWAP stop | -10% / -16% / -22%, 21% (61) | +9% / -24% / -53%, 27% (11) | -22% / -37% / -53%, 18% (17) | -6% / -14% / -21%, 23% (44) |

The VWAP stop was hit on 50 of 61 of these trades; the band-or-VWAP stop on 54.

## 3. Exits on the band at 10:00, a cent a leg

| exit | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| hold to 15:45 | +12% / +6% / +1%, 30% (172) | +105% / +57% / +8%, 37% (19) | +4% / -6% / -13%, 29% (105) | +25% / +11% / -3%, 31% (67) |
| live (call: all out at 3x; put: trail from 3x, 40% giveback) | -2% / -6% / -10%, 33% (172) | +41% / +22% / +6%, 47% (19) | -1% / -8% / -14%, 32% (105) | -3% / -10% / -16%, 33% (67) |
| out when back through VWAP (half-hour checks) | +10% / +4% / -1%, 21% (172) | +115% / +69% / +20%, 37% (19) | +18% / +9% / +1%, 24% (105) | -2% / -16% / -31%, 16% (67) |
| out when back through the band or VWAP (the paper's stop) | +10% / +4% / -2%, 19% (172) | +121% / +75% / +27%, 37% (19) | +16% / +6% / -1%, 22% (105) | -0% / -14% / -29%, 13% (67) |
| live, plus the VWAP stop | -1% / -6% / -9%, 23% (172) | +53% / +35% / +19%, 42% (19) | +9% / +2% / -4%, 27% (105) | -18% / -24% / -27%, 18% (67) |

## 3. Exits on the band at 10:00, 5% of the price a side

| exit | all | last 3 months | rising months | falling months |
|---|---|---|---|---|
| hold to 15:45 | +3% / -2% / -8%, 30% (172) | +88% / +44% / -1%, 37% (19) | -4% / -13% / -20%, 29% (105) | +14% / +2% / -11%, 31% (67) |
| live (call: all out at 3x; put: trail from 3x, 40% giveback) | -8% / -12% / -16%, 32% (172) | +38% / +22% / +7%, 47% (19) | -8% / -14% / -20%, 31% (105) | -8% / -15% / -20%, 33% (67) |
| out when back through VWAP (half-hour checks) | +2% / -3% / -9%, 21% (172) | +98% / +55% / +11%, 37% (19) | +9% / +1% / -6%, 24% (105) | -10% / -23% / -36%, 16% (67) |
| out when back through the band or VWAP (the paper's stop) | +1% / -4% / -9%, 18% (172) | +104% / +61% / +17%, 37% (19) | +7% / -2% / -8%, 21% (105) | -8% / -21% / -34%, 13% (67) |
| live, plus the VWAP stop | -9% / -13% / -17%, 23% (172) | +45% / +29% / +15%, 42% (19) | +1% / -6% / -11%, 26% (105) | -24% / -30% / -34%, 18% (67) |

The VWAP stop was hit on 133 of 172 of these trades; the band-or-VWAP stop on 145.

## 4. As an account ($500, one contract for up to half the ledger)

| entry and exit | cost | trades (skipped) | end | worst fall |
|---|---|---|---|---|
| ours, live exit | a cent a leg | 4 (57) | $106 | -79% |
| ours, live exit | 5% of the price a side | 3 (58) | $151 | -70% |
| ours, live plus the VWAP stop | a cent a leg | 5 (56) | $134 | -73% |
| ours, live plus the VWAP stop | 5% of the price a side | 8 (53) | $130 | -74% |
| the band at 10:00, live exit | a cent a leg | 20 (152) | $72 | -89% |
| the band at 10:00, live exit | 5% of the price a side | 24 (148) | $39 | -94% |
| the band at 10:00, the paper's stop | a cent a leg | 17 (155) | $60 | -88% |
| the band at 10:00, the paper's stop | 5% of the price a side | 15 (157) | $64 | -87% |

## 5. The bar (written 2026-12-11 before the run)

The band entry or the VWAP exit replaces the live one on the shadow ledger only if it is better by 10 points or more without its best two in rising and in falling months, with 60 or more trades in each arm.

- the band entry at 10:00 against ours (both on the live exit), a cent a leg: 172 against 61 trades; without the best two, rising months +62% points, falling months -29% points. Fails.
- the band entry at 10:00 against ours (both on the live exit), 5% of the price a side: 172 against 61 trades; without the best two, rising months +58% points, falling months -29% points. Fails.
- exit 'out when back through VWAP (half-hour checks)' against the live exit, on our entry, a cent a leg: 61 against 61 trades; without the best two, rising months +16% points, falling months -51% points. Fails.
- exit 'out when back through VWAP (half-hour checks)' against the live exit, on our entry, 5% of the price a side: 61 against 61 trades; without the best two, rising months +15% points, falling months -52% points. Fails.
- exit 'out when back through the band or VWAP (the paper's stop)' against the live exit, on our entry, a cent a leg: 61 against 61 trades; without the best two, rising months +29% points, falling months -42% points. Fails.
- exit 'out when back through the band or VWAP (the paper's stop)' against the live exit, on our entry, 5% of the price a side: 61 against 61 trades; without the best two, rising months +27% points, falling months -43% points. Fails.
- exit 'live, plus the VWAP stop' against the live exit, on our entry, a cent a leg: 61 against 61 trades; without the best two, rising months +26% points, falling months -29% points. Fails.
- exit 'live, plus the VWAP stop' against the live exit, on our entry, 5% of the price a side: 61 against 61 trades; without the best two, rising months +25% points, falling months -30% points. Fails.
