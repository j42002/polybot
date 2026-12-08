# SAFE forward test (safe5)

Updated 2026-12-08 15:54 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 20/100 (no verdict) · research target 20/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 67 · settled: 67 · **trades at +10s: 20** · no trade (moved out of the 55-85c band or unconfirmed): 47
- Win rate **85.0%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +25.35** at $10 a trade · per settled signal +0.38 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (13 blocks, used for the verdict): -0.71 to +3.25 · simple (diagnostic): -0.97 to +3.50
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +24.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 31/67 | 31 | +81.63 | 4 |
| +10s (primary) | 20/67 | 20 | +25.35 | 5 |
| +20s | 17/67 | 17 | +5.28 | 5 |
| +30s | 15/67 | 15 | -3.77 | 8 |
- 3:00 left: 14 trades, win 86%, P&L +17.85
- 2:00 left: 6 trades, win 83%, P&L +7.50

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.74s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 8/20
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
