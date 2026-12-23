# SAFE forward test (safe5)

Updated 2026-12-23 03:01 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 112/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 287 · settled: 287 · **trades at +10s: 112** · no trade (moved out of the 55-85c band or unconfirmed): 175
- Win rate **84.8%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +135.77** at $10 a trade · per settled signal +0.47 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (66 blocks, used for the verdict): +0.32 to +2.11 · simple (diagnostic): +0.28 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +131.67

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 157/287 | 157 | +267.45 | 7 |
| +10s (primary) | 112/287 | 112 | +135.77 | 8 |
| +20s | 83/287 | 83 | -2.51 | 9 |
| +30s | 75/287 | 75 | -18.01 | 12 |
- 3:00 left: 56 trades, win 77%, P&L +1.51
- 2:00 left: 56 trades, win 93%, P&L +134.26

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 39/112
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
