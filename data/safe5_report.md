# SAFE forward test (safe5)

Updated 2026-12-13 05:56 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 48/100 (no verdict) · research target 48/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 133 · settled: 133 · **trades at +10s: 48** · no trade (moved out of the 55-85c band or unconfirmed): 85
- Win rate **81.2%** vs break-even 75.6% (price paid + fee)
- **P&L after fees +42.80** at $10 a trade · per settled signal +0.32 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (28 blocks, used for the verdict): -0.54 to +2.32 · simple (diagnostic): -0.68 to +2.47
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +40.97

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 65/133 | 65 | +122.76 | 5 |
| +10s (primary) | 48/133 | 48 | +42.80 | 6 |
| +20s | 39/133 | 39 | -11.20 | 6 |
| +30s | 34/133 | 34 | -20.56 | 9 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 20 trades, win 90%, P&L +42.10

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 14/48
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
