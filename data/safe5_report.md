# SAFE forward test (safe5)

Updated 2026-12-24 10:25 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 120/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 302 · settled: 302 · **trades at +10s: 120** · no trade (moved out of the 55-85c band or unconfirmed): 182
- Win rate **85.8%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +160.42** at $10 a trade · per settled signal +0.53 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (71 blocks, used for the verdict): +0.49 to +2.18 · simple (diagnostic): +0.46 to +2.21
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +156.03

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 167/302 | 167 | +300.25 | 7 |
| +10s (primary) | 120/302 | 120 | +160.42 | 8 |
| +20s | 88/302 | 88 | +8.22 | 10 |
| +30s | 79/302 | 79 | -9.17 | 13 |
- 3:00 left: 61 trades, win 79%, P&L +17.19
- 2:00 left: 59 trades, win 93%, P&L +143.23

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 42/120
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
