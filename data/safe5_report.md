# SAFE forward test (safe5)

Updated 2026-12-29 20:35 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 161/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 376 · settled: 376 · **trades at +10s: 161** · no trade (moved out of the 55-85c band or unconfirmed): 215
- Win rate **85.7%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +231.07** at $10 a trade · per settled signal +0.61 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (93 blocks, used for the verdict): +0.66 to +2.21 · simple (diagnostic): +0.67 to +2.20
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +224.99

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 219/376 | 219 | +393.14 | 10 |
| +10s (primary) | 161/376 | 161 | +231.07 | 12 |
| +20s | 116/376 | 116 | +37.45 | 14 |
| +30s | 100/376 | 100 | -1.12 | 17 |
- 3:00 left: 76 trades, win 82%, P&L +53.53
- 2:00 left: 85 trades, win 89%, P&L +177.54

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 7 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 47/161
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
