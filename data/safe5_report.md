# SAFE forward test (safe5)

Updated 2026-12-26 07:10 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 137/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 329 · settled: 329 · **trades at +10s: 137** · no trade (moved out of the 55-85c band or unconfirmed): 192
- Win rate **84.7%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +167.68** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (79 blocks, used for the verdict): +0.36 to +2.08 · simple (diagnostic): +0.38 to +2.07
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +162.59

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 188/329 | 188 | +324.55 | 8 |
| +10s (primary) | 137/329 | 137 | +167.68 | 9 |
| +20s | 101/329 | 101 | -6.40 | 11 |
| +30s | 89/329 | 89 | -23.21 | 14 |
- 3:00 left: 68 trades, win 79%, P&L +26.76
- 2:00 left: 69 trades, win 90%, P&L +140.92

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 46/137
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
