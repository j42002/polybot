# SAFE forward test (safe5)

Updated 2026-12-20 01:14 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 90/100 (no verdict) · research target 90/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 232 · settled: 232 · **trades at +10s: 90** · no trade (moved out of the 55-85c band or unconfirmed): 142
- Win rate **84.4%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +116.33** at $10 a trade · per settled signal +0.50 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (53 blocks, used for the verdict): +0.24 to +2.35 · simple (diagnostic): +0.23 to +2.36
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +112.90

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 127/232 | 127 | +211.54 | 6 |
| +10s (primary) | 90/232 | 90 | +116.33 | 7 |
| +20s | 66/232 | 66 | +0.14 | 8 |
| +30s | 59/232 | 59 | -17.05 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 45 trades, win 93%, P&L +114.52

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 26/90
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
