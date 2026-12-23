# SAFE forward test (safe5)

Updated 2026-12-23 00:10 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 111/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 285 · settled: 285 · **trades at +10s: 111** · no trade (moved out of the 55-85c band or unconfirmed): 174
- Win rate **84.7%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +134.15** at $10 a trade · per settled signal +0.47 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (65 blocks, used for the verdict): +0.30 to +2.11 · simple (diagnostic): +0.27 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +130.07

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 156/285 | 156 | +265.83 | 7 |
| +10s (primary) | 111/285 | 111 | +134.15 | 8 |
| +20s | 82/285 | 82 | -4.13 | 9 |
| +30s | 74/285 | 74 | -19.63 | 12 |
- 3:00 left: 55 trades, win 76%, P&L -0.11
- 2:00 left: 56 trades, win 93%, P&L +134.26

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 38/111
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
