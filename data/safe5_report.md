# SAFE forward test (safe5)

Updated 2026-12-13 00:14 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 43/100 (no verdict) · research target 43/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 126 · settled: 126 · **trades at +10s: 43** · no trade (moved out of the 55-85c band or unconfirmed): 83
- Win rate **79.1%** vs break-even 75.7% (price paid + fee)
- **P&L after fees +24.87** at $10 a trade · per settled signal +0.20 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (26 blocks, used for the verdict): -0.95 to +2.11 · simple (diagnostic): -1.15 to +2.31
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +23.24

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 60/126 | 60 | +102.71 | 4 |
| +10s (primary) | 43/126 | 43 | +24.87 | 5 |
| +20s | 35/126 | 35 | -23.16 | 5 |
| +30s | 31/126 | 31 | -27.00 | 8 |
- 3:00 left: 28 trades, win 75%, P&L +0.70
- 2:00 left: 15 trades, win 87%, P&L +24.17

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 13/43
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
