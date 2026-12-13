# SUNDAY_TESTS 90: the ledger stake rule as an account

Stored trades on real option prices (entryminute.json, opengate.json, gapdown.json), each rule's live exit, run in date order from $500. Cells: end of the account (money put in when a refill was used), worst fall, trades taken / skipped, average a trade taken and the same without its best three. The filters that keep a live ledger out on some days (weekday, event day, expiry week, the SMH switch) are not applied: this is the stake rule alone on every stored signal.

## spy_open_drive and its put twin, 10:00, a cent a leg (60 trades, 2024-03-14 to 2026-11-27)

| stake rule | all | rising months | falling months |
|---|---|---|---|
| one contract, up to half the ledger (live) | $105, -79%, 7/53, -41% / -91% | $108, -79%, 12/5, -27% / -66% | $181, -67%, 3/40, -60% / +nan% |
| (a) one contract, up to the whole ledger | $4, -99%, 5/55, -70% / -100% | $34, -93%, 13/4, -30% / -66% | $41, -92%, 3/40, -99% / +nan% |
| (c) one contract of at most $100, one refill to $500 | $380, -46%, 13/47, -4% / -50% | $395, -51%, 9/8, -5% / -79% | $485, -16%, 4/39, -2% / -93% |

## spy_open_drive and its put twin, 10:00, 10% a side (60 trades, 2024-03-14 to 2026-11-27)

| stake rule | all | rising months | falling months |
|---|---|---|---|
| one contract, up to half the ledger (live) | $149, -70%, 3/57, -90% / +nan% | $141, -72%, 6/11, -50% / -90% | $152, -70%, 3/40, -67% / +nan% |
| (a) one contract, up to the whole ledger | $65, -87%, 3/57, -91% / +nan% | $78, -84%, 5/12, -70% / -98% | $6, -99%, 4/39, -75% / -100% |
| (c) one contract of at most $100, one refill to $500 | $297, -74%, 8/52, -24% / -80% | $297, -73%, 7/10, -28% / -88% | $499, -0%, 1/42, -1% / +nan% |

## stock_open_drive (NVDA, TSLA calls), 10% a side (116 trades, 2024-02-09 to 2026-11-09)

| stake rule | all | rising months | falling months |
|---|---|---|---|
| one contract, up to half the ledger (live) | $51, -90%, 7/109, -89% / -100% | $42, -92%, 8/69, -87% / -99% | $54, -89%, 10/29, -10% / -100% |
| (a) one contract, up to the whole ledger | $10, -98%, 3/113, -77% / +nan% | $9, -98%, 7/70, -85% / -99% | $24, -95%, 2/37, -100% / +nan% |
| (c) one contract of at most $100, one refill to $500 | $1 of $1,000 in, -100%, 16/100, -93% / -99% | $757 of $1,000 in, -96%, 27/50, -8% / -69% | $450, -74%, 11/28, +11% / -97% |

## nvda_gapdown_put, 10% a side (131 trades, 2024-02-15 to 2026-11-05)

| stake rule | all | rising months | falling months |
|---|---|---|---|
| one contract, up to half the ledger (live) | $448, -89%, 39/92, +11% / -8% | $535, -87%, 46/47, +19% / +4% | $147, -71%, 11/27, -31% / -82% |
| (a) one contract, up to the whole ledger | $0, -100%, 6/125, -19% / -92% | $19, -99%, 40/53, +4% / -15% | $65, -91%, 23/15, -11% / -42% |
| (b) the nearest further-out contract half the ledger buys | $771, -97%, 70/61, +24% / +12% | $20, -98%, 46/47, +1% / -16% | $31, -95%, 27/11, -11% / -40% |
| (c) one contract of at most $100, one refill to $500 | $519, -71%, 26/105, +15% / -13% | $900, -35%, 17/76, +49% / +10% | $120, -76%, 9/29, -49% / -95% |

## The bar (written 2026-12-06 before the run)

A stake rule replaces the current one only if its account ends higher (net of any refill) with a worst fall no deeper in rising and in falling months at both costs, and its average a trade without the best three is no worse.

- spy_open_drive and its put twin, 10:00, a cent a leg: (a) one contract, up to the whole ledger: fails.
- spy_open_drive and its put twin, 10:00, a cent a leg: (c) one contract of at most $100, one refill to $500: passes on this set.
- spy_open_drive and its put twin, 10:00, 10% a side: (a) one contract, up to the whole ledger: fails.
- spy_open_drive and its put twin, 10:00, 10% a side: (c) one contract of at most $100, one refill to $500: fails.
- stock_open_drive (NVDA, TSLA calls), 10% a side: (a) one contract, up to the whole ledger: fails.
- stock_open_drive (NVDA, TSLA calls), 10% a side: (c) one contract of at most $100, one refill to $500: fails.
- nvda_gapdown_put, 10% a side: (a) one contract, up to the whole ledger: fails.
- nvda_gapdown_put, 10% a side: (b) the nearest further-out contract half the ledger buys: fails.
- nvda_gapdown_put, 10% a side: (c) one contract of at most $100, one refill to $500: fails.
