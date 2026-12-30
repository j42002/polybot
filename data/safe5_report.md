# SAFE forward test (safe5)

Updated 2026-12-30 16:35 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 165/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 386 · settled: 385 · **trades at +10s: 165** · no trade (moved out of the 55-85c band or unconfirmed): 220
- Win rate **85.5%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +231.21** at $10 a trade · per settled signal +0.60 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (96 blocks, used for the verdict): +0.63 to +2.17 · simple (diagnostic): +0.64 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +224.98

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 226/386 | 225 | +400.72 | 11 |
| +10s (primary) | 166/386 | 165 | +231.21 | 13 |
| +20s | 119/386 | 118 | +31.04 | 15 |
| +30s | 102/386 | 101 | -11.34 | 18 |
- 3:00 left: 78 trades, win 81%, P&L +46.24
- 2:00 left: 87 trades, win 90%, P&L +184.97

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 48/165
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
