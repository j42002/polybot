# SAFE forward test (safe5)

Updated 2026-12-16 18:23 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 66/100 (no verdict) · research target 66/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 180 · settled: 180 · **trades at +10s: 66** · no trade (moved out of the 55-85c band or unconfirmed): 114
- Win rate **83.3%** vs break-even 75.7% (price paid + fee)
- **P&L after fees +76.71** at $10 a trade · per settled signal +0.43 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (38 blocks, used for the verdict): -0.14 to +2.47 · simple (diagnostic): -0.11 to +2.44
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +74.19

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 94/180 | 94 | +177.81 | 5 |
| +10s (primary) | 66/180 | 66 | +76.71 | 6 |
| +20s | 49/180 | 49 | -7.27 | 6 |
| +30s | 42/180 | 42 | -24.86 | 9 |
- 3:00 left: 32 trades, win 72%, P&L -12.05
- 2:00 left: 34 trades, win 94%, P&L +88.76

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 18/66
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
