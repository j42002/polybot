# SAFE forward test (safe5)

Updated 2027-01-01 03:51 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 180/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 410 · settled: 410 · **trades at +10s: 180** · no trade (moved out of the 55-85c band or unconfirmed): 230
- Win rate **85.6%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +255.74** at $10 a trade · per settled signal +0.62 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (103 blocks, used for the verdict): +0.69 to +2.15 · simple (diagnostic): +0.70 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +248.92

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 242/410 | 242 | +417.51 | 11 |
| +10s (primary) | 180/410 | 180 | +255.74 | 13 |
| +20s | 126/410 | 126 | +26.31 | 15 |
| +30s | 109/410 | 109 | -16.07 | 19 |
- 3:00 left: 86 trades, win 81%, P&L +59.16
- 2:00 left: 94 trades, win 89%, P&L +196.58

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 51/180
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
