# SAFE forward test (safe5)

Updated 2026-12-23 19:11 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 115/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 295 · settled: 295 · **trades at +10s: 115** · no trade (moved out of the 55-85c band or unconfirmed): 180
- Win rate **85.2%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +147.39** at $10 a trade · per settled signal +0.50 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (68 blocks, used for the verdict): +0.40 to +2.16 · simple (diagnostic): +0.37 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +143.16

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 162/295 | 162 | +287.22 | 7 |
| +10s (primary) | 115/295 | 115 | +147.39 | 8 |
| +20s | 84/295 | 84 | -0.20 | 10 |
| +30s | 76/295 | 76 | -15.70 | 13 |
- 3:00 left: 57 trades, win 77%, P&L +5.91
- 2:00 left: 58 trades, win 93%, P&L +141.48

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 39/115
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
