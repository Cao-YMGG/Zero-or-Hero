# Opportunity scores

279 rows, 227 ideas after dropping later mentions of the same stock and direction on the same day, 2026-10-29 to 2026-12-02 (22 sessions). Moves are the stock from the listed time to the close, signed the idea's way. `right` = closed the right side of the entry; `paid` = moved at least +1% the idea's way, about what a same-day 0.35-delta option needs (OPENGATE.md); `avg vs SPY` = the move minus what SPY did over the same minutes, signed the same way, so a put on a day everything fell gets no credit for the tape; `beat SPY` = share with that number above zero. A type earns attention at 20 ideas with `paid` and `avg vs SPY` both above the all-ideas line, and without its best idea. Rebuilt by `python -m zoh.research.opportunities`.

## All ideas

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| all ideas | 227 | 51% | 26% | -0.01% | -0.04% | +0.05% | 49% |

## By source

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| premarket | 105 | 51% | 30% | +0.04% | -0.04% | +0.12% | 52% |
| intraday | 99 | 47% | 20% | -0.09% | -0.18% | -0.06% | 42% |
| sniper | 17 | 65% | 41% | +0.28% | +0.08% | +0.40% | 71% |
| review | 6 | 67% | 17% | -0.15% | -0.40% | -0.21% | 50% |

## By direction

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| call | 134 | 48% | 25% | -0.22% | -0.28% | +0.07% | 49% |
| put | 93 | 56% | 28% | +0.31% | +0.22% | +0.04% | 49% |

## By action (picked or only listed)

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| none | 198 | 50% | 26% | -0.01% | -0.05% | +0.04% | 47% |
| shadow | 15 | 60% | 27% | +0.16% | -0.08% | +0.14% | 67% |
| real | 13 | 54% | 23% | -0.22% | -0.44% | +0.12% | 62% |
| bot | 1 | 100% | 0% | +0.10% | - | +0.76% | 100% |

## By conviction (what I thought when I listed it; stated since 2026-11-13)

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| not stated | 150 | 52% | 26% | +0.04% | -0.01% | +0.04% | 47% |
| yes | 28 | 57% | 25% | -0.02% | -0.15% | +0.13% | 64% |
| no | 27 | 52% | 30% | -0.07% | -0.31% | +0.03% | 52% |
| maybe | 22 | 36% | 23% | -0.26% | -0.66% | +0.10% | 45% |

## By distance from the day's best price when listed (since 2026-11-17)

How far the stock was from its session high (a call) or low (a put) before the listed time: an idea listed at the extreme is one the day's move has already been made for (the post-mortems' top cause is `chased`).

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| at the day's extreme (under 0.25%) | 57 | 46% | 14% | -0.41% | -0.49% | -0.48% | 40% |
| 0.25% to 1% from it | 92 | 59% | 35% | +0.51% | +0.43% | +0.49% | 57% |
| 1% or more from it | 78 | 46% | 24% | -0.33% | -0.43% | -0.08% | 47% |

## After the market (since 2026-11-18, all rows)

The move with beta times SPY's move over the same minutes taken out (60-day beta; these names carry about twice SPY). An idea is mostly a bet on the market that day; this is what is left for the stock itself. A group earns attention when it is positive here, not when the tape happened to go its way.

| group | ideas | positive after the market | avg after the market | w/o best | avg raw move |
|---|---|---|---|---|---|
| all ideas | 227 | 49% | +0.00% | -0.03% | -0.01% |
| picked (sniper or intraday pick) | 28 | 71% | +0.53% | +0.42% | -0.02% |
| listed, not picked | 199 | 46% | -0.07% | -0.10% | -0.01% |
| call | 134 | 50% | +0.23% | +0.18% | -0.23% |
| put | 93 | 47% | -0.32% | -0.39% | +0.31% |
| conviction yes | 28 | 71% | +0.53% | +0.42% | -0.02% |
| conviction no | 27 | 52% | +0.55% | +0.34% | -0.07% |
| conviction maybe | 22 | 27% | -0.13% | -0.37% | -0.26% |
| company_news | 58 | 53% | +0.14% | +0.03% | -0.44% |
| sector_move | 23 | 26% | -0.45% | -0.58% | -0.51% |
| analyst | 23 | 61% | +0.58% | +0.48% | +0.88% |
| sector_intraday | 21 | 38% | -0.44% | -0.55% | +0.72% |
| relative_weakness | 17 | 53% | +0.11% | -0.26% | -0.14% |
| peer_readthrough | 11 | 64% | +0.63% | +0.21% | +1.36% |
| gapdown_rebound | 10 | 60% | +0.59% | +0.33% | -0.73% |
| rotation_laggard | 9 | 33% | -0.77% | -1.16% | -1.38% |
| sympathy | 9 | 33% | +0.15% | -0.31% | -0.51% |
| financing_fade | 8 | 25% | -0.92% | -1.21% | +0.53% |
| sell_the_news | 6 | 50% | -1.38% | -1.88% | -1.64% |
| earnings_reaction | 6 | 67% | +0.23% | -0.17% | +1.72% |
| relative_strength | 6 | 50% | +0.31% | -0.14% | +0.80% |
| sniper | 5 | 100% | +0.75% | +0.54% | +0.82% |
| ma_acquirer | 3 | 100% | +1.34% | +0.60% | +2.47% |
| news_heating | 3 | 0% | -0.96% | -1.42% | -0.64% |

## The 13:16 would-be picks (the comeback bar)

No pick at the 13:16 check-in since 2026-11-16 (CLAUDE.md); the file lists what it would have picked with conviction yes. The pick comes back when 10 of these hold 4 or more that went 1% further their way. So far 1 logged, 0 went 1% further. Every mention counts here, also one that repeats a morning idea.

| date | time | stock | way | move to the close | vs SPY |
|---|---|---|---|---|---|
| 2026-11-16 | 13:17 | MU | put | +0.53% | +0.26% |

## By type

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| company_news | 58 | 52% | 28% | -0.44% | -0.58% | -0.17% | 52% |
| sector_move | 23 | 43% | 9% | -0.51% | -0.61% | -0.19% | 26% |
| analyst | 23 | 61% | 35% | +0.88% | +0.58% | +0.81% | 65% |
| sector_intraday | 21 | 57% | 33% | +0.72% | +0.35% | +0.27% | 52% |
| relative_weakness | 17 | 41% | 18% | -0.14% | -0.53% | -0.14% | 41% |
| peer_readthrough | 11 | 45% | 45% | +1.36% | +0.75% | +1.09% | 64% |
| gapdown_rebound | 10 | 40% | 10% | -0.73% | -0.94% | -0.35% | 30% |
| rotation_laggard | 9 | 33% | 11% | -1.38% | -1.83% | -0.59% | 33% |
| sympathy | 9 | 56% | 22% | -0.51% | -0.86% | -0.14% | 44% |
| financing_fade | 8 | 62% | 38% | +0.53% | +0.22% | -0.13% | 50% |
| sell_the_news | 6 | 50% | 17% | -1.64% | -2.87% | -1.67% | 50% |
| earnings_reaction | 6 | 83% | 33% | +1.72% | +0.92% | +1.18% | 67% |
| relative_strength | 6 | 83% | 50% | +0.80% | +0.62% | +0.40% | 50% |
| sniper | 5 | 80% | 40% | +0.82% | +0.49% | +0.19% | 80% |
| ma_acquirer | 3 | 67% | 33% | +2.47% | +0.29% | +2.17% | 67% |
| news_heating | 3 | 0% | 0% | -0.64% | -0.92% | +0.08% | 67% |
| other types (fewer than 3 ideas each) | 9 | 22% | 22% | -0.81% | -1.23% | -0.42% | 44% |

## By type, last 10 sessions

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| company_news | 11 | 45% | 27% | -1.12% | -1.41% | -0.42% | 45% |
| analyst | 10 | 20% | 10% | -0.41% | -0.74% | +0.03% | 50% |
| sector_intraday | 10 | 60% | 30% | +1.24% | +0.48% | +0.53% | 50% |
| sniper | 5 | 80% | 40% | +0.82% | +0.49% | +0.19% | 80% |
| relative_weakness | 3 | 33% | 33% | +1.63% | -0.57% | +1.28% | 33% |
| other types (fewer than 3 ideas each) | 9 | 56% | 33% | -0.50% | -0.94% | +0.36% | 56% |

## Why the wrong ones were wrong

38 of 111 wrong ideas have a post-mortem (journal/opportunity_reviews.csv, written each evening since 2026-11-13). One cause each; a cause that keeps coming back is a habit to change.

| cause | 中文 | wrong ideas | share | avg move | types it shows up in |
|---|---|---|---|---|---|
| chased | 追在延伸处 | 10 | 26% | -1.76% | sector_intraday 4, company_news 3, relative_weakness 2 |
| priced_in | 已经在价格里 | 8 | 21% | -2.34% | company_news 4, analyst 2, sympathy 1 |
| tide | 被大盘带走 | 7 | 18% | -2.02% | analyst 4, company_news 2, sector_move 1 |
| noise | 没有可学的 | 4 | 11% | -0.23% | gapdown_rebound 1, sector_move 1, analyst 1 |
| no_catalyst | 没有自己的消息 | 3 | 8% | -1.25% | relative_weakness 2, company_news 1 |
| timing | 时间不对 | 3 | 8% | -1.07% | company_news 1, gapdown_rebound 1, sector_intraday 1 |
| reversal | 逆势 | 2 | 5% | -1.91% | gapdown_rebound 1, sector_intraday 1 |
| misread_news | 消息读反了 | 1 | 3% | -2.22% | company_news 1 |
