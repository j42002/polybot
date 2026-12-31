# SAFE forward test (safe5)

Updated 2026-12-31 04:59 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 170/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 393 · settled: 393 · **trades at +10s: 170** · no trade (moved out of the 55-85c band or unconfirmed): 223
- Win rate **85.9%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +250.40** at $10 a trade · per settled signal +0.64 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (98 blocks, used for the verdict): +0.72 to +2.22 · simple (diagnostic): +0.73 to +2.21
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +243.95

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 230/393 | 230 | +419.91 | 11 |
| +10s (primary) | 170/393 | 170 | +250.40 | 13 |
| +20s | 120/393 | 120 | +35.99 | 15 |
| +30s | 103/393 | 103 | -6.39 | 19 |
- 3:00 left: 81 trades, win 81%, P&L +55.71
- 2:00 left: 89 trades, win 90%, P&L +194.69

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 49/170
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
