---
polybot_auto: true
updated: 2026-11-30 22:15 UTC
tags: [results, fees]
---
# Fee Audit


## Finding: the live Polymarket US BTC fee is 0.11; the judged 5m cohort scores with 0.095

- **Evidence:**
  - `data/mirror15/quotes.csv`. The read-only Mirror job reads the live gateway `feeCoefficient` at every maker15 decision time.
  - BTC 5m: 267/267 successful reads = **0.11**, from 2026-11-28 03:27 UTC to 2026-11-30 21:57 UTC (8 reads missing).
  - BTC 15m: 249/249 successful reads = **0.11**, from 2026-11-28 01:27 UTC (26 missing: event not yet listed).
- **Judged code:** `agent.py:79` `FEE_RATE = 0.095`. agent.py:336 fetches the market's `feeCoefficient` but never uses it. Every v18+ ticket row logs `fee_rate=0.095`, and grade.py uses each row's logged rate.
- **Unknown:** the coefficient in force before 2026-11-28. agent.py:78 records 0.095 "seen live" earlier. The change date is not observed.

## Decision taken: none, by design

The 5m experiment is frozen. Its score is **not** rewritten. `lab/fees/fee_sensitivity.py` reports the same 89 trades under separate assumptions (`lab/fees/SENSITIVITY.md`):

| | Assumption | Total | Per trade (95% range) | Break-even |
|---|---|---|---|---|
| A | 0.095 judged (official, reproduces data/report.md exactly) | −109.40 | −1.23 (−3.62 to +1.16) | 46.0% |
| B | 0.11 observed | −116.91 | −1.31 (−3.70 to +1.08) | 46.3% |
| C | zero fee | −61.91 | −0.70 (−3.08 to +1.69) | 43.8% |
| D | 0.11 + 1c worse entry | −134.82 | −1.51 (−3.85 to +0.82) | 47.3% |

- **Reading:** the fee gap costs about $7.50 over 89 trades.
- The cohort is negative **even with no fee at all**, so the fee is not the reason the 5m strategy loses: the 43% win rate is the reason.
- Snapshot of these numbers taken 2026-11-30. The live report regenerates as trades are added.

## Owner decision needed

How to show this, as a reporting change only (the score stays the same either way):

1. Add line B to `data/report.md` as a clearly labelled sensitivity line, or
2. keep it only in `lab/fees/SENSITIVITY.md`.

## Guards added

- `lab/fees/fee_registry.py`: every fee with venue, category, market, side, formula, coefficient, effective date, source, retrieved date, confidence and era. Historical records are never edited; a change is a new record.
- `lab/fees/FROZEN_FEES.json` + `tests/test_fees.py`: fingerprints of every judged fee formula and constant. A change fails CI unless a migration entry names a new experiment version and a note. Mutation-checked: setting `grade.US_FEE = 0.11` fails the test.
- `data/fees/current_snapshot.json`: observed live coefficients, regenerated in the team-checks run.

## Reference only (never used for scoring here)

- International Polymarket publishes crypto taker 0.07 and sports 0.05 (`shares × coef × p × (1−p)`), with feesEnabled checked per market. US residents are restricted from that venue, so it is not a target.
- New Polymarket US research must read each market's own `feeCoefficient` at decision time and store it with the row.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
