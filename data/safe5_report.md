# SAFE forward test (safe5)

Updated 2026-12-20 09:48 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 94/100 (no verdict) · research target 94/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 240 · settled: 240 · **trades at +10s: 94** · no trade (moved out of the 55-85c band or unconfirmed): 146
- Win rate **84.0%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +114.17** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (56 blocks, used for the verdict): +0.18 to +2.25 · simple (diagnostic): +0.17 to +2.26
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +110.61

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 132/240 | 132 | +216.52 | 6 |
| +10s (primary) | 94/240 | 94 | +114.17 | 7 |
| +20s | 69/240 | 69 | -6.50 | 8 |
| +30s | 61/240 | 61 | -25.71 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 49 trades, win 92%, P&L +112.36

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 27/94
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
