# SAFE forward test (safe5)

Updated 2026-12-31 01:10 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 169/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 391 · settled: 391 · **trades at +10s: 169** · no trade (moved out of the 55-85c band or unconfirmed): 222
- Win rate **85.8%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +246.96** at $10 a trade · per settled signal +0.63 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (97 blocks, used for the verdict): +0.71 to +2.21 · simple (diagnostic): +0.72 to +2.21
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +240.55

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 229/391 | 229 | +416.47 | 11 |
| +10s (primary) | 169/391 | 169 | +246.96 | 13 |
| +20s | 120/391 | 120 | +35.99 | 15 |
| +30s | 103/391 | 103 | -6.39 | 19 |
- 3:00 left: 80 trades, win 81%, P&L +52.27
- 2:00 left: 89 trades, win 90%, P&L +194.69

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 49/169
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
