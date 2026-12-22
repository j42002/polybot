# SAFE forward test (safe5)

Updated 2026-12-22 01:20 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 105/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 268 · settled: 268 · **trades at +10s: 105** · no trade (moved out of the 55-85c band or unconfirmed): 163
- Win rate **83.8%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +121.97** at $10 a trade · per settled signal +0.46 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (62 blocks, used for the verdict): +0.21 to +2.12 · simple (diagnostic): +0.17 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +118.04

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 148/268 | 148 | +243.02 | 7 |
| +10s (primary) | 105/268 | 105 | +121.97 | 8 |
| +20s | 76/268 | 76 | -16.31 | 9 |
| +30s | 67/268 | 67 | -37.83 | 12 |
- 3:00 left: 50 trades, win 74%, P&L -10.40
- 2:00 left: 55 trades, win 93%, P&L +132.37

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.055, below 0 on 33/105
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
