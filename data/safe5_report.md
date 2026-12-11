# SAFE forward test (safe5)

Updated 2026-12-11 18:50 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 29/100 (no verdict) · research target 29/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 104 · settled: 104 · **trades at +10s: 29** · no trade (moved out of the 55-85c band or unconfirmed): 75
- Win rate **79.3%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +20.21** at $10 a trade · per settled signal +0.19 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (21 blocks, used for the verdict): -1.29 to +2.68 · simple (diagnostic): -1.43 to +2.82
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +19.13

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 44/104 | 44 | +90.72 | 4 |
| +10s (primary) | 29/104 | 29 | +20.21 | 5 |
| +20s | 22/104 | 22 | -21.38 | 5 |
| +30s | 21/104 | 21 | -25.15 | 8 |
- 3:00 left: 19 trades, win 79%, P&L +11.10
- 2:00 left: 10 trades, win 80%, P&L +9.11

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.046, below 0 on 10/29
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
