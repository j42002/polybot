# SAFE forward test (safe5)

Updated 2026-12-14 07:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 55/100 (no verdict) · research target 55/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 148 · settled: 148 · **trades at +10s: 55** · no trade (moved out of the 55-85c band or unconfirmed): 93
- Win rate **80.0%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +35.83** at $10 a trade · per settled signal +0.24 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (31 blocks, used for the verdict): -0.86 to +2.17 · simple (diagnostic): -0.84 to +2.14
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +33.76

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 77/148 | 77 | +123.53 | 5 |
| +10s (primary) | 55/148 | 55 | +35.83 | 6 |
| +20s | 45/148 | 45 | -20.47 | 6 |
| +30s | 39/148 | 39 | -32.27 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 25 trades, win 92%, P&L +55.59

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 17/55
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
