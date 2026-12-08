# Opportunity scores

282 rows, 230 ideas after dropping later mentions of the same stock and direction on the same day, 2026-10-29 to 2026-12-08 (24 sessions). Moves are the stock from the listed time to the close, signed the idea's way. `right` = closed the right side of the entry; `paid` = moved at least +1% the idea's way, about what a same-day 0.35-delta option needs (OPENGATE.md); `avg vs SPY` = the move minus what SPY did over the same minutes, signed the same way, so a put on a day everything fell gets no credit for the tape; `beat SPY` = share with that number above zero. A type earns attention at 20 ideas with `paid` and `avg vs SPY` both above the all-ideas line, and without its best idea. Rebuilt by `python -m zoh.research.opportunities`.

## All ideas

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| all ideas | 230 | 51% | 26% | -0.02% | -0.05% | +0.05% | 49% |

## By source

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| premarket | 106 | 52% | 29% | +0.04% | -0.03% | +0.13% | 53% |
| intraday | 99 | 47% | 20% | -0.09% | -0.18% | -0.06% | 42% |
| sniper | 19 | 58% | 37% | +0.13% | -0.06% | +0.24% | 63% |
| review | 6 | 67% | 17% | -0.15% | -0.40% | -0.21% | 50% |

## By direction

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| call | 137 | 47% | 24% | -0.23% | -0.29% | +0.05% | 49% |
| put | 93 | 56% | 28% | +0.31% | +0.22% | +0.04% | 49% |

## By action (picked or only listed)

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| none | 199 | 50% | 26% | -0.00% | -0.05% | +0.04% | 47% |
| shadow | 17 | 53% | 24% | +0.00% | -0.22% | -0.01% | 59% |
| real | 13 | 54% | 23% | -0.22% | -0.44% | +0.12% | 62% |
| bot | 1 | 100% | 0% | +0.10% | - | +0.76% | 100% |

## By conviction (what I thought when I listed it; stated since 2026-11-13)

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| not stated | 150 | 52% | 26% | +0.04% | -0.01% | +0.04% | 47% |
| yes | 30 | 53% | 23% | -0.09% | -0.22% | +0.04% | 60% |
| no | 27 | 52% | 30% | -0.07% | -0.31% | +0.03% | 52% |
| maybe | 23 | 39% | 22% | -0.23% | -0.61% | +0.13% | 48% |

## By distance from the day's best price when listed (since 2026-11-17)

How far the stock was from its session high (a call) or low (a put) before the listed time: an idea listed at the extreme is one the day's move has already been made for (the post-mortems' top cause is `chased`).

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| at the day's extreme (under 0.25%) | 58 | 45% | 14% | -0.41% | -0.48% | -0.48% | 40% |
| 0.25% to 1% from it | 93 | 58% | 34% | +0.48% | +0.40% | +0.47% | 56% |
| 1% or more from it | 79 | 47% | 24% | -0.32% | -0.42% | -0.07% | 48% |

## By the opening gap, the idea's way (since 2026-12-07, all rows)

The stock's open against the prior close, signed the idea's way: how much of the idea the open had already taken (T7's line for a sniper is about 3% on a major broker's upgrade, 1.5% on a weaker catalyst; the post-mortems' second cause is `priced_in`).

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| opened against it | 82 | 52% | 22% | -0.04% | -0.14% | +0.05% | 49% |
| under 1.5% its way | 58 | 47% | 21% | -0.34% | -0.45% | -0.11% | 53% |
| 1.5% to 3% its way | 40 | 48% | 30% | +0.10% | -0.07% | +0.28% | 48% |
| 3% or more its way | 50 | 56% | 34% | +0.31% | +0.16% | +0.03% | 46% |

## After the market (since 2026-11-18, all rows)

The move with beta times SPY's move over the same minutes taken out (60-day beta; these names carry about twice SPY). An idea is mostly a bet on the market that day; this is what is left for the stock itself. A group earns attention when it is positive here, not when the tape happened to go its way.

| group | ideas | positive after the market | avg after the market | w/o best | avg raw move |
|---|---|---|---|---|---|
| all ideas | 230 | 49% | -0.01% | -0.04% | -0.02% |
| picked (sniper or intraday pick) | 30 | 67% | +0.39% | +0.29% | -0.09% |
| listed, not picked | 200 | 46% | -0.07% | -0.10% | -0.00% |
| call | 137 | 50% | +0.20% | +0.16% | -0.23% |
| put | 93 | 47% | -0.32% | -0.39% | +0.31% |
| conviction yes | 30 | 67% | +0.39% | +0.29% | -0.09% |
| conviction no | 27 | 52% | +0.55% | +0.34% | -0.07% |
| conviction maybe | 23 | 30% | -0.11% | -0.34% | -0.23% |
| company_news | 59 | 54% | +0.14% | +0.03% | -0.42% |
| sector_move | 23 | 26% | -0.45% | -0.58% | -0.51% |
| analyst | 23 | 61% | +0.58% | +0.48% | +0.88% |
| sector_intraday | 21 | 38% | -0.44% | -0.55% | +0.72% |
| relative_weakness | 17 | 53% | +0.11% | -0.26% | -0.14% |
| peer_readthrough | 11 | 64% | +0.63% | +0.21% | +1.36% |
| gapdown_rebound | 10 | 60% | +0.59% | +0.33% | -0.73% |
| rotation_laggard | 9 | 33% | -0.77% | -1.16% | -1.38% |
| sympathy | 9 | 33% | +0.15% | -0.31% | -0.51% |
| financing_fade | 8 | 25% | -0.92% | -1.21% | +0.53% |
| sniper | 7 | 71% | +0.11% | -0.14% | +0.26% |
| sell_the_news | 6 | 50% | -1.38% | -1.88% | -1.64% |
| earnings_reaction | 6 | 67% | +0.23% | -0.17% | +1.72% |
| relative_strength | 6 | 50% | +0.31% | -0.14% | +0.80% |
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
| company_news | 59 | 53% | 27% | -0.42% | -0.56% | -0.16% | 53% |
| sector_move | 23 | 43% | 9% | -0.51% | -0.61% | -0.19% | 26% |
| analyst | 23 | 61% | 35% | +0.88% | +0.58% | +0.81% | 65% |
| sector_intraday | 21 | 57% | 33% | +0.72% | +0.35% | +0.27% | 52% |
| relative_weakness | 17 | 41% | 18% | -0.14% | -0.53% | -0.14% | 41% |
| peer_readthrough | 11 | 45% | 45% | +1.36% | +0.75% | +1.09% | 64% |
| gapdown_rebound | 10 | 40% | 10% | -0.73% | -0.94% | -0.35% | 30% |
| rotation_laggard | 9 | 33% | 11% | -1.38% | -1.83% | -0.59% | 33% |
| sympathy | 9 | 56% | 22% | -0.51% | -0.86% | -0.14% | 44% |
| financing_fade | 8 | 62% | 38% | +0.53% | +0.22% | -0.13% | 50% |
| sniper | 7 | 57% | 29% | +0.26% | -0.05% | -0.20% | 57% |
| sell_the_news | 6 | 50% | 17% | -1.64% | -2.87% | -1.67% | 50% |
| earnings_reaction | 6 | 83% | 33% | +1.72% | +0.92% | +1.18% | 67% |
| relative_strength | 6 | 83% | 50% | +0.80% | +0.62% | +0.40% | 50% |
| ma_acquirer | 3 | 67% | 33% | +2.47% | +0.29% | +2.17% | 67% |
| news_heating | 3 | 0% | 0% | -0.64% | -0.92% | +0.08% | 67% |
| other types (fewer than 3 ideas each) | 9 | 22% | 22% | -0.81% | -1.23% | -0.42% | 44% |

## By type, last 10 sessions

| group | ideas | right | paid (>= +1%) | avg move | avg w/o best | avg vs SPY | beat SPY |
|---|---|---|---|---|---|---|---|
| sniper | 7 | 57% | 29% | +0.26% | -0.05% | -0.20% | 57% |
| company_news | 6 | 50% | 33% | -1.59% | -2.20% | -0.47% | 50% |
| sector_intraday | 5 | 40% | 40% | +2.11% | +0.61% | +1.13% | 40% |
| analyst | 4 | 50% | 25% | +0.45% | -0.22% | +0.27% | 50% |
| other types (fewer than 3 ideas each) | 7 | 43% | 43% | +0.08% | -0.91% | +0.93% | 57% |

## Why the wrong ones were wrong

40 of 113 wrong ideas have a post-mortem (journal/opportunity_reviews.csv, written each evening since 2026-11-13). One cause each; a cause that keeps coming back is a habit to change.

| cause | 中文 | wrong ideas | share | avg move | types it shows up in |
|---|---|---|---|---|---|
| priced_in | 已经在价格里 | 10 | 25% | -2.10% | company_news 4, sniper 3, analyst 2 |
| chased | 追在延伸处 | 10 | 25% | -1.76% | sector_intraday 4, company_news 3, relative_weakness 2 |
| tide | 被大盘带走 | 7 | 18% | -2.02% | analyst 4, company_news 2, sector_move 1 |
| noise | 没有可学的 | 4 | 10% | -0.23% | gapdown_rebound 1, sector_move 1, analyst 1 |
| no_catalyst | 没有自己的消息 | 3 | 8% | -1.25% | relative_weakness 2, company_news 1 |
| timing | 时间不对 | 3 | 8% | -1.07% | company_news 1, gapdown_rebound 1, sector_intraday 1 |
| reversal | 逆势 | 2 | 5% | -1.91% | gapdown_rebound 1, sector_intraday 1 |
| misread_news | 消息读反了 | 1 | 2% | -2.22% | company_news 1 |
