# Blind test of the morning judgment (30 days answered of 30)

Brier score per claim (lower is better; always 0.50 scores 0.250). Baseline: the gap-bucket table alone.
Volatility model: SPY's last 20 open-to-close moves as a normal spread (arithmetic on the packet only).

| claim | forecaster | gap baseline | volatility model | always 0.50 | days |
|---|---|---|---|---|---|
| p_up | 0.251 | 0.254 | 0.250 | 0.250 | 30 |
| p_quiet | 0.103 | 0.168 | 0.073 | 0.250 | 30 |
| p_above_prev | 0.209 | 0.227 | 0.225 | 0.250 | 30 |

Spread of the blind p_up: 0.48 to 0.52; 0 of 30 outside 0.40-0.60.
- p_up 0.45-0.55: 30 days, SPY closed above its open on 12

| id | date | gap | open to close | p_up | p_quiet | p_above_prev | live p_up | why |
|---|---|---|---|---|---|---|---|---|
| c10918bb | 2026-07-01 | -0.3 | +0.10% | 0.49 | 0.68 | 0.36 |  | small gap down, yields up |
| 91483f3e | 2026-07-02 | 0.42 | -0.35% | 0.51 | 0.63 | 0.66 |  | NFP day, +0.42% gap, mixed |
| a2725e04 | 2026-07-07 | -0.12 | -0.33% | 0.5 | 0.68 | 0.46 |  | rotation, flat |
| f635f18c | 2026-07-09 | 0.33 | +0.58% | 0.5 | 0.62 | 0.6 |  | +0.33% gap split chips vs software |
| d5d2576b | 2026-07-10 | -0.03 | +0.39% | 0.5 | 0.74 | 0.5 |  | flat, mixed |
| 1302f8f4 | 2026-07-14 | 0.46 | +0.12% | 0.5 | 0.68 | 0.68 |  | CPI, +0.46% |
| e13de092 | 2026-07-20 | 0.43 | -0.67% | 0.5 | 0.7 | 0.62 |  | rebound gap +0.43% after a -1% day |
| 933dc9c3 | 2026-07-22 | -0.3 | +0.11% | 0.49 | 0.76 | 0.4 |  | -0.3% gap, chips weak, calm |
| 0b03a779 | 2026-07-27 | 0.83 | -0.78% | 0.5 | 0.62 | 0.74 |  | +0.8% relief gap |
| 7868e125 | 2026-07-29 | -0.04 | -1.42% | 0.48 | 0.52 | 0.47 |  | FOMC, flat, chip selloff |
| 6910b222 | 2026-08-03 | 0.52 | +1.10% | 0.5 | 0.72 | 0.72 |  | broad gap up ~0.5%, mixed |
| 5196b3d1 | 2026-08-05 | 0.47 | -0.78% | 0.48 | 0.62 | 0.67 |  | breakout after two up days, +0.47% gap |
| 07a92a73 | 2026-08-07 | 0.42 | +0.29% | 0.5 | 0.66 | 0.65 |  | payrolls, +0.42% gap |
| 88583ece | 2026-08-10 | -0.07 | +0.06% | 0.5 | 0.67 | 0.48 |  | flat at new high after a run |
| f442df29 | 2026-08-11 | 0.15 | -0.51% | 0.5 | 0.76 | 0.52 |  | sideways near highs, +0.15% |
| 1d2ce3c2 | 2026-08-12 | 0.37 | -0.29% | 0.5 | 0.72 | 0.66 |  | CPI, +0.37% |
| 20b39c80 | 2026-08-14 | 0.12 | -0.28% | 0.51 | 0.78 | 0.54 |  | Friday, top of range, +0.12% |
| 67a1ec74 | 2026-08-17 | 0.04 | -0.45% | 0.52 | 0.76 | 0.52 |  | uptrend, flat |
| a73bb193 | 2026-08-18 | -0.46 | -0.16% | 0.5 | 0.7 | 0.31 |  | chip rotation, -0.46% gap |
| fd70e7ff | 2026-08-24 | -0.2 | -0.17% | 0.5 | 0.77 | 0.43 |  | -0.2% gap, week of drift down |
| db7e3edd | 2026-08-26 | -0.11 | +0.18% | 0.5 | 0.76 | 0.46 |  | flat, slow drift down |
| 80954956 | 2026-09-01 | -0.64 | -0.03% | 0.5 | 0.74 | 0.2 |  | risk-off gap down ~0.6% |
| f058b109 | 2026-09-04 | -0.21 | -0.24% | 0.5 | 0.77 | 0.4 |  | very calm, NFP, -0.21% gap |
| 86264f63 | 2026-09-16 | 0.34 | -0.72% | 0.5 | 0.78 | 0.65 |  | Fed day, +0.34% gap |
| 5585e071 | 2026-09-21 | 0.64 | +0.95% | 0.48 | 0.72 | 0.74 |  | +0.64% broad gap, calm |
| 1f6fd892 | 2026-09-22 | 0.13 | -0.08% | 0.5 | 0.82 | 0.52 |  | low vol, +0.13% |
| 7ac6ab46 | 2026-09-24 | -0.58 | +0.41% | 0.52 | 0.74 | 0.27 |  | -0.58% gap, calm |
| 920ec117 | 2026-09-25 | 0.37 | +0.33% | 0.5 | 0.76 | 0.63 |  | +0.37% gap, calm |
| 360c3762 | 2026-09-28 | -0.32 | -0.36% | 0.5 | 0.74 | 0.4 |  | -0.3% gap, NVDA results, cross-asset swing |
| f73fe803 | 2026-09-30 | 0.44 | -0.50% | 0.5 | 0.75 | 0.65 |  | +0.4% gap, yields up |
