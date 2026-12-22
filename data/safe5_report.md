# SAFE forward test (safe5)

Updated 2026-12-22 08:57 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 108/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 275 · settled: 275 · **trades at +10s: 108** · no trade (moved out of the 55-85c band or unconfirmed): 167
- Win rate **84.3%** vs break-even 76.3% (price paid + fee)
- **P&L after fees +128.76** at $10 a trade · per settled signal +0.47 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (64 blocks, used for the verdict): +0.26 to +2.12 · simple (diagnostic): +0.22 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +124.75

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 152/275 | 152 | +254.74 | 7 |
| +10s (primary) | 108/275 | 108 | +128.76 | 8 |
| +20s | 79/275 | 79 | -9.52 | 9 |
| +30s | 70/275 | 70 | -31.04 | 12 |
- 3:00 left: 53 trades, win 75%, P&L -3.61
- 2:00 left: 55 trades, win 93%, P&L +132.37

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 35/108
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
