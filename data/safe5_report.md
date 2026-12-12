# SAFE forward test (safe5)

Updated 2026-12-12 18:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 36/100 (no verdict) · research target 36/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 118 · settled: 118 · **trades at +10s: 36** · no trade (moved out of the 55-85c band or unconfirmed): 82
- Win rate **75.0%** vs break-even 75.3% (price paid + fee)
- **P&L after fees +3.96** at $10 a trade · per settled signal +0.03 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (25 blocks, used for the verdict): -1.65 to +1.87 · simple (diagnostic): -1.92 to +2.14
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +2.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 53/118 | 53 | +81.98 | 4 |
| +10s (primary) | 36/118 | 36 | +3.96 | 5 |
| +20s | 28/118 | 28 | -44.07 | 5 |
| +30s | 25/118 | 25 | -41.60 | 8 |
- 3:00 left: 24 trades, win 71%, P&L -12.77
- 2:00 left: 12 trades, win 83%, P&L +16.73

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 10/36
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
