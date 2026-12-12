# SAFE forward test (safe5)

Updated 2026-12-12 22:20 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 42/100 (no verdict) · research target 42/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 125 · settled: 125 · **trades at +10s: 42** · no trade (moved out of the 55-85c band or unconfirmed): 83
- Win rate **78.6%** vs break-even 75.5% (price paid + fee)
- **P&L after fees +22.70** at $10 a trade · per settled signal +0.18 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (26 blocks, used for the verdict): -1.00 to +2.08 · simple (diagnostic): -1.23 to +2.31
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +21.10

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 59/125 | 59 | +100.54 | 4 |
| +10s (primary) | 42/125 | 42 | +22.70 | 5 |
| +20s | 34/125 | 34 | -25.33 | 5 |
| +30s | 30/125 | 30 | -29.17 | 8 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 14 trades, win 86%, P&L +22.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 12/42
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
