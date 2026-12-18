# SAFE forward test (safe5)

Updated 2026-12-18 04:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 73/100 (no verdict) · research target 73/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 202 · settled: 202 · **trades at +10s: 73** · no trade (moved out of the 55-85c band or unconfirmed): 129
- Win rate **84.9%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +96.80** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (44 blocks, used for the verdict): +0.13 to +2.52 · simple (diagnostic): +0.16 to +2.49
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +94.05

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 107/202 | 107 | +196.62 | 5 |
| +10s (primary) | 73/202 | 73 | +96.80 | 6 |
| +20s | 56/202 | 56 | +7.97 | 6 |
| +30s | 49/202 | 49 | -9.18 | 9 |
- 3:00 left: 36 trades, win 75%, P&L -1.24
- 2:00 left: 37 trades, win 95%, P&L +98.04

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 23/73
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
