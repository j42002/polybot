# SAFE forward test (safe5)

Updated 2026-12-12 10:01 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 32/100 (no verdict) · research target 32/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 111 · settled: 111 · **trades at +10s: 32** · no trade (moved out of the 55-85c band or unconfirmed): 79
- Win rate **78.1%** vs break-even 75.6% (price paid + fee)
- **P&L after fees +18.79** at $10 a trade · per settled signal +0.17 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (23 blocks, used for the verdict): -1.29 to +2.47 · simple (diagnostic): -1.48 to +2.66
- Max drawdown -25.75 · fee 0.11 sensitivity (not judged): +17.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 48/111 | 48 | +91.76 | 4 |
| +10s (primary) | 32/111 | 32 | +18.79 | 5 |
| +20s | 25/111 | 25 | -25.54 | 5 |
| +30s | 23/111 | 23 | -33.12 | 8 |
- 3:00 left: 21 trades, win 76%, P&L +5.87
- 2:00 left: 11 trades, win 82%, P&L +12.92

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 10/32
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
