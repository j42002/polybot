# SAFE forward test (safe5)

Updated 2026-12-27 18:23 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 147/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 348 · settled: 348 · **trades at +10s: 147** · no trade (moved out of the 55-85c band or unconfirmed): 201
- Win rate **85.0%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +186.58** at $10 a trade · per settled signal +0.54 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (84 blocks, used for the verdict): +0.46 to +2.08 · simple (diagnostic): +0.46 to +2.08
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +181.13

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 202/348 | 202 | +333.31 | 9 |
| +10s (primary) | 147/348 | 147 | +186.58 | 10 |
| +20s | 109/348 | 109 | +5.46 | 12 |
| +30s | 97/348 | 97 | -11.50 | 15 |
- 3:00 left: 71 trades, win 80%, P&L +35.95
- 2:00 left: 76 trades, win 89%, P&L +150.63

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 47/147
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
