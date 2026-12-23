# SAFE forward test (safe5)

Updated 2026-12-23 18:14 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 114/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 294 · settled: 294 · **trades at +10s: 114** · no trade (moved out of the 55-85c band or unconfirmed): 180
- Win rate **85.1%** vs break-even 76.5% (price paid + fee)
- **P&L after fees +144.78** at $10 a trade · per settled signal +0.49 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (68 blocks, used for the verdict): +0.39 to +2.15 · simple (diagnostic): +0.35 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +140.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 161/294 | 161 | +284.61 | 7 |
| +10s (primary) | 114/294 | 114 | +144.78 | 8 |
| +20s | 84/294 | 84 | -0.20 | 10 |
| +30s | 76/294 | 76 | -15.70 | 13 |
- 3:00 left: 57 trades, win 77%, P&L +5.91
- 2:00 left: 57 trades, win 93%, P&L +138.87

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 39/114
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
