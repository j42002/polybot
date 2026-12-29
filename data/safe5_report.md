# SAFE forward test (safe5)

Updated 2026-12-29 04:41 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 156/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 369 · settled: 369 · **trades at +10s: 156** · no trade (moved out of the 55-85c band or unconfirmed): 213
- Win rate **85.3%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +209.56** at $10 a trade · per settled signal +0.57 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (90 blocks, used for the verdict): +0.55 to +2.13 · simple (diagnostic): +0.56 to +2.13
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +203.71

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 213/369 | 213 | +363.46 | 10 |
| +10s (primary) | 156/369 | 156 | +209.56 | 12 |
| +20s | 113/369 | 113 | +24.75 | 14 |
| +30s | 99/369 | 99 | -2.87 | 17 |
- 3:00 left: 74 trades, win 81%, P&L +47.97
- 2:00 left: 82 trades, win 89%, P&L +161.59

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 7 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 47/156
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
