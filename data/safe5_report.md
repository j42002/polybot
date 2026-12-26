# SAFE forward test (safe5)

Updated 2026-12-26 17:38 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 139/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 334 · settled: 334 · **trades at +10s: 139** · no trade (moved out of the 55-85c band or unconfirmed): 195
- Win rate **84.9%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +174.05** at $10 a trade · per settled signal +0.52 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (80 blocks, used for the verdict): +0.41 to +2.09 · simple (diagnostic): +0.42 to +2.09
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +168.88

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 191/334 | 191 | +333.09 | 8 |
| +10s (primary) | 139/334 | 139 | +174.05 | 9 |
| +20s | 102/334 | 102 | -2.96 | 11 |
| +30s | 90/334 | 90 | -19.77 | 14 |
- 3:00 left: 68 trades, win 79%, P&L +26.76
- 2:00 left: 71 trades, win 90%, P&L +147.29

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 46/139
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
