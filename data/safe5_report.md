# SAFE forward test (safe5)

Updated 2026-12-27 15:32 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 146/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 348 · settled: 347 · **trades at +10s: 146** · no trade (moved out of the 55-85c band or unconfirmed): 201
- Win rate **84.9%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +184.56** at $10 a trade · per settled signal +0.53 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (83 blocks, used for the verdict): +0.45 to +2.08 · simple (diagnostic): +0.45 to +2.08
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +179.13

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 202/348 | 201 | +327.54 | 9 |
| +10s (primary) | 147/348 | 146 | +184.56 | 10 |
| +20s | 109/348 | 108 | +3.44 | 12 |
| +30s | 97/348 | 96 | -13.52 | 15 |
- 3:00 left: 71 trades, win 80%, P&L +35.95
- 2:00 left: 75 trades, win 89%, P&L +148.61

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.056, below 0 on 46/146
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
