# SAFE forward test (safe5)

Updated 2026-12-11 09:21 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 28/100 (no verdict) · research target 28/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 100 · settled: 100 · **trades at +10s: 28** · no trade (moved out of the 55-85c band or unconfirmed): 72
- Win rate **82.1%** vs break-even 75.7% (price paid + fee)
- **P&L after fees +30.35** at $10 a trade · per settled signal +0.30 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (20 blocks, used for the verdict): -0.81 to +2.98 · simple (diagnostic): -0.98 to +3.14
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +29.29

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 43/100 | 43 | +100.86 | 4 |
| +10s (primary) | 28/100 | 28 | +30.35 | 5 |
| +20s | 21/100 | 21 | -11.24 | 5 |
| +30s | 20/100 | 20 | -15.01 | 8 |
- 3:00 left: 18 trades, win 83%, P&L +21.24
- 2:00 left: 10 trades, win 80%, P&L +9.11

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 9/28
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
