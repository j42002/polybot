# SAFE forward test (safe5)

Updated 2026-12-13 07:50 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 50/100 (no verdict) · research target 50/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 135 · settled: 135 · **trades at +10s: 50** · no trade (moved out of the 55-85c band or unconfirmed): 85
- Win rate **82.0%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +47.00** at $10 a trade · per settled signal +0.35 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (28 blocks, used for the verdict): -0.45 to +2.33 · simple (diagnostic): -0.57 to +2.45
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +45.11

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 67/135 | 67 | +126.96 | 5 |
| +10s (primary) | 50/135 | 50 | +47.00 | 6 |
| +20s | 40/135 | 40 | -9.31 | 6 |
| +30s | 35/135 | 35 | -18.67 | 9 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 22 trades, win 91%, P&L +46.30

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 15/50
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
