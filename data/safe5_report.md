# SAFE forward test (safe5)

Updated 2026-12-29 01:49 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 154/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 367 · settled: 367 · **trades at +10s: 154** · no trade (moved out of the 55-85c band or unconfirmed): 213
- Win rate **85.1%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +201.92** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (89 blocks, used for the verdict): +0.52 to +2.11 · simple (diagnostic): +0.52 to +2.10
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +196.16

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 211/367 | 211 | +355.82 | 10 |
| +10s (primary) | 154/367 | 154 | +201.92 | 12 |
| +20s | 112/367 | 112 | +21.31 | 14 |
| +30s | 99/367 | 99 | -2.87 | 17 |
- 3:00 left: 74 trades, win 81%, P&L +47.97
- 2:00 left: 80 trades, win 89%, P&L +153.95

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 7 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 47/154
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
