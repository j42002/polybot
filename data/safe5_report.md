# SAFE forward test (safe5)

Updated 2026-12-19 22:23 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 89/100 (no verdict) · research target 89/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 231 · settled: 231 · **trades at +10s: 89** · no trade (moved out of the 55-85c band or unconfirmed): 142
- Win rate **85.4%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +126.58** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (53 blocks, used for the verdict): +0.37 to +2.48 · simple (diagnostic): +0.38 to +2.47
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +123.19

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 126/231 | 126 | +221.79 | 6 |
| +10s (primary) | 89/231 | 89 | +126.58 | 7 |
| +20s | 65/231 | 65 | +10.39 | 8 |
| +30s | 58/231 | 58 | -6.76 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 44 trades, win 95%, P&L +124.77

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 26/89
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
