# SAFE forward test (safe5)

Updated 2026-12-13 04:59 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 46/100 (no verdict) · research target 46/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 131 · settled: 131 · **trades at +10s: 46** · no trade (moved out of the 55-85c band or unconfirmed): 85
- Win rate **80.4%** vs break-even 75.3% (price paid + fee)
- **P&L after fees +38.60** at $10 a trade · per settled signal +0.29 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (28 blocks, used for the verdict): -0.63 to +2.31 · simple (diagnostic): -0.80 to +2.48
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +36.83

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 63/131 | 63 | +118.56 | 5 |
| +10s (primary) | 46/131 | 46 | +38.60 | 6 |
| +20s | 38/131 | 38 | -13.09 | 6 |
| +30s | 33/131 | 33 | -22.45 | 9 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 18 trades, win 89%, P&L +37.90

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 13/46
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
