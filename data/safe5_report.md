# SAFE forward test (safe5)

Updated 2027-01-01 18:08 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 182/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 414 · settled: 414 · **trades at +10s: 182** · no trade (moved out of the 55-85c band or unconfirmed): 232
- Win rate **85.7%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +261.64** at $10 a trade · per settled signal +0.63 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (105 blocks, used for the verdict): +0.72 to +2.16 · simple (diagnostic): +0.72 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +254.75

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 244/414 | 244 | +423.41 | 11 |
| +10s (primary) | 182/414 | 182 | +261.64 | 13 |
| +20s | 127/414 | 127 | +28.77 | 15 |
| +30s | 110/414 | 110 | -13.61 | 19 |
- 3:00 left: 87 trades, win 82%, P&L +62.60
- 2:00 left: 95 trades, win 89%, P&L +199.04

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 52/182
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
