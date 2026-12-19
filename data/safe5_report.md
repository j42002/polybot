# SAFE forward test (safe5)

Updated 2026-12-19 21:26 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 87/100 (no verdict) · research target 87/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 229 · settled: 229 · **trades at +10s: 87** · no trade (moved out of the 55-85c band or unconfirmed): 142
- Win rate **85.1%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +119.72** at $10 a trade · per settled signal +0.52 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (52 blocks, used for the verdict): +0.30 to +2.45 · simple (diagnostic): +0.31 to +2.44
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +116.41

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 124/229 | 124 | +214.93 | 6 |
| +10s (primary) | 87/229 | 87 | +119.72 | 7 |
| +20s | 64/229 | 64 | +7.93 | 8 |
| +30s | 57/229 | 57 | -9.22 | 11 |
- 3:00 left: 43 trades, win 74%, P&L -5.05
- 2:00 left: 44 trades, win 95%, P&L +124.77

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 25/87
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
