# SAFE forward test (safe5)

Updated 2026-12-23 13:29 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 113/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 290 · settled: 290 · **trades at +10s: 113** · no trade (moved out of the 55-85c band or unconfirmed): 177
- Win rate **85.0%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +140.17** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (67 blocks, used for the verdict): +0.35 to +2.13 · simple (diagnostic): +0.31 to +2.17
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +136.02

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 159/290 | 159 | +274.95 | 7 |
| +10s (primary) | 113/290 | 113 | +140.17 | 8 |
| +20s | 84/290 | 84 | -0.20 | 9 |
| +30s | 76/290 | 76 | -15.70 | 12 |
- 3:00 left: 57 trades, win 77%, P&L +5.91
- 2:00 left: 56 trades, win 93%, P&L +134.26

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 39/113
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
