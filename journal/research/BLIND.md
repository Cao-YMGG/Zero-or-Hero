# Blind test of the morning judgment (2026-11-30)

Owner: "能搭个黑盒测试环境吗" (part 2 of 2; part 1 is the bot replay, REPLAY.md). Does the morning call have skill when
hindsight is taken away? `zoh/blind.py` turns a past trading day into a packet holding only what was known at 08:30 ET
(20 sessions of daily bars, the 08:30 pre-market against the previous close, the overnight headlines with dates
masked, the scheduled releases, the weekday). The date is hidden, the answer key is kept apart, and each forecaster
is a fresh subagent with no memory that reads its one file and uses no other tool.

## How it was made clean (the first run was thrown away)
The forecasters themselves found two leaks in the first run: (1) a later day's packet held an earlier packet's day
in its 20-session history, so one packet showed another's answer; (2) CLAUDE.md, which every forecaster in this
repository reads, records outcomes of days from 2026-10-07 on, and one forecaster recognised 11-20 from it. A file
read is also cut off near 25,000 tokens, so ten packets did not fit. The clean run: days from 2026-07-01 to
2026-09-30 only (after the model's training data ends and before CLAUDE.md records any outcome), at most three days a
file, each 21 or more sessions apart (no packet's history holds another's day), shuffled. 30 days, 12 forecasters,
each reported reading only its own file.

## Result (30 days, Brier score, lower is better; always 0.50 scores 0.250)
| claim | blind forecaster | gap table (20 years) | volatility arithmetic | always 0.50 |
|---|---|---|---|---|
| SPY closes above its open | 0.251 | 0.254 | 0.250 | 0.250 |
| open to close under 1% | 0.103 | 0.168 | **0.073** | 0.250 |
| closes above the previous close | **0.209** | 0.227 | 0.225 | 0.250 |

The volatility arithmetic reads only the packet: SPY's last 20 open-to-close moves as a normal spread around zero.

- **Direction: no skill.** Every p_up sat between 0.48 and 0.52, and the score is that of a coin. SPY closed above its
  open on 12 of the 30 days. This is the same as the live record (25 mornings since 10-01, Brier 0.246).
- **Size: judgment made it worse than arithmetic.** 28 of the 30 summer days moved under 1%; the forecasters said
  0.71 on average, the arithmetic 0.93. They pulled toward the middle and read headlines as risk.
- **Close above the previous close: a little better than both mechanical models** (0.209 against 0.225-0.227). On 30
  days the difference is within noise.

## What it changes
- Direction stays near 0.50 in the forecasts and the morning call, as CLAUDE.md already says; the blind run gives no
  reason to spend more effort there.
- The day forecasts' size claims ("open to close under 1%") are written beside the volatility arithmetic's number
  from now on, and both are scored (additive: the evening file gets a `vol_model` line); after 40 scored days the
  Sunday review says which one to keep.
- A summer of calm days is one kind of market. October and November cannot be run blind inside this repository
  (CLAUDE.md records them); a forecaster started outside it (a cloud session with no repository) could run them, and
  that is the next step when there is reason to spend it.

## Running it again
`python -m zoh.blind make --n 30 --out DIR --seed N` (Alpaca keys), then one fresh subagent per `DIR/prompt_K.md`, told
to read that one file and use no other tool, then `python -m zoh.blind score DIR answers.json`. A new seed draws other
days from the same window; packets and keys stay out of the repository so a later forecaster cannot read them.
Results of the first clean run: journal/blind/2026-11-30/ (score, answers, batches).
