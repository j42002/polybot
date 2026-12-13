# SAFE forward test (safe5)

Updated 2026-12-13 06:53 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 49/100 (no verdict) · research target 49/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 134 · settled: 134 · **trades at +10s: 49** · no trade (moved out of the 55-85c band or unconfirmed): 85
- Win rate **81.6%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +44.69** at $10 a trade · per settled signal +0.33 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (28 blocks, used for the verdict): -0.50 to +2.32 · simple (diagnostic): -0.63 to +2.45
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +42.83

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 66/134 | 66 | +124.65 | 5 |
| +10s (primary) | 49/134 | 49 | +44.69 | 6 |
| +20s | 40/134 | 40 | -9.31 | 6 |
| +30s | 35/134 | 35 | -18.67 | 9 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 21 trades, win 90%, P&L +43.99

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 15/49
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
