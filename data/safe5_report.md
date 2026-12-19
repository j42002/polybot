# SAFE forward test (safe5)

Updated 2026-12-19 05:16 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 81/100 (no verdict) · research target 81/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 217 · settled: 217 · **trades at +10s: 81** · no trade (moved out of the 55-85c band or unconfirmed): 136
- Win rate **85.2%** vs break-even 76.3% (price paid + fee)
- **P&L after fees +108.30** at $10 a trade · per settled signal +0.50 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (49 blocks, used for the verdict): +0.21 to +2.46 · simple (diagnostic): +0.24 to +2.43
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +105.27

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 116/217 | 116 | +209.62 | 6 |
| +10s (primary) | 81/217 | 81 | +108.30 | 7 |
| +20s | 60/217 | 60 | +4.76 | 8 |
| +30s | 53/217 | 53 | -12.39 | 11 |
- 3:00 left: 39 trades, win 74%, P&L -5.84
- 2:00 left: 42 trades, win 95%, P&L +114.14

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 25/81
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
