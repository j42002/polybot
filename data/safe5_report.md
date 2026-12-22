# SAFE forward test (safe5)

Updated 2026-12-22 08:00 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 107/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 273 · settled: 273 · **trades at +10s: 107** · no trade (moved out of the 55-85c band or unconfirmed): 166
- Win rate **84.1%** vs break-even 76.3% (price paid + fee)
- **P&L after fees +126.74** at $10 a trade · per settled signal +0.46 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (63 blocks, used for the verdict): +0.25 to +2.12 · simple (diagnostic): +0.21 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +122.75

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 151/273 | 151 | +252.72 | 7 |
| +10s (primary) | 107/273 | 107 | +126.74 | 8 |
| +20s | 78/273 | 78 | -11.54 | 9 |
| +30s | 69/273 | 69 | -33.06 | 12 |
- 3:00 left: 52 trades, win 75%, P&L -5.63
- 2:00 left: 55 trades, win 93%, P&L +132.37

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 34/107
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
