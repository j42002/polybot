# SAFE forward test (safe5)

Updated 2026-12-15 10:07 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 58/100 (no verdict) · research target 58/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 161 · settled: 161 · **trades at +10s: 58** · no trade (moved out of the 55-85c band or unconfirmed): 103
- Win rate **81.0%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +46.50** at $10 a trade · per settled signal +0.29 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (33 blocks, used for the verdict): -0.65 to +2.25 · simple (diagnostic): -0.62 to +2.23
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +44.31

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 83/161 | 83 | +132.12 | 5 |
| +10s (primary) | 58/161 | 58 | +46.50 | 6 |
| +20s | 46/161 | 46 | -18.01 | 6 |
| +30s | 40/161 | 40 | -29.81 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 28 trades, win 93%, P&L +66.26

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 17/58
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
