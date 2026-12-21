# SAFE forward test (safe5)

Updated 2026-12-21 08:13 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 101/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 256 · settled: 256 · **trades at +10s: 101** · no trade (moved out of the 55-85c band or unconfirmed): 155
- Win rate **84.2%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +122.69** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (60 blocks, used for the verdict): +0.23 to +2.20 · simple (diagnostic): +0.21 to +2.22
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +118.89

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 142/256 | 142 | +236.38 | 6 |
| +10s (primary) | 101/256 | 101 | +122.69 | 7 |
| +20s | 73/256 | 73 | -10.07 | 8 |
| +30s | 65/256 | 65 | -29.28 | 11 |
- 3:00 left: 47 trades, win 74%, P&L -4.16
- 2:00 left: 54 trades, win 93%, P&L +126.85

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.057, below 0 on 30/101
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
