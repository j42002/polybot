# SAFE forward test (safe5)

Updated 2026-12-24 00:55 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 118/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 299 · settled: 299 · **trades at +10s: 118** · no trade (moved out of the 55-85c band or unconfirmed): 181
- Win rate **85.6%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +153.92** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (69 blocks, used for the verdict): +0.45 to +2.16 · simple (diagnostic): +0.41 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +149.61

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 165/299 | 165 | +293.75 | 7 |
| +10s (primary) | 118/299 | 118 | +153.92 | 8 |
| +20s | 87/299 | 87 | +6.33 | 10 |
| +30s | 79/299 | 79 | -9.17 | 13 |
- 3:00 left: 59 trades, win 78%, P&L +10.69
- 2:00 left: 59 trades, win 93%, P&L +143.23

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 41/118
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
