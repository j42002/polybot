# SAFE forward test (safe5)

Updated 2026-12-29 13:54 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 159/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 373 · settled: 373 · **trades at +10s: 159** · no trade (moved out of the 55-85c band or unconfirmed): 214
- Win rate **85.5%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +219.73** at $10 a trade · per settled signal +0.59 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (92 blocks, used for the verdict): +0.61 to +2.16 · simple (diagnostic): +0.61 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +213.77

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 216/373 | 216 | +376.28 | 10 |
| +10s (primary) | 159/373 | 159 | +219.73 | 12 |
| +20s | 115/373 | 115 | +30.31 | 14 |
| +30s | 100/373 | 100 | -1.12 | 17 |
- 3:00 left: 76 trades, win 82%, P&L +53.53
- 2:00 left: 83 trades, win 89%, P&L +166.20

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 7 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 47/159
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
