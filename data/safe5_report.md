# SAFE forward test (safe5)

Updated 2026-12-27 22:12 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 148/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 349 · settled: 349 · **trades at +10s: 148** · no trade (moved out of the 55-85c band or unconfirmed): 201
- Win rate **85.1%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +190.39** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (85 blocks, used for the verdict): +0.48 to +2.09 · simple (diagnostic): +0.48 to +2.09
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +184.90

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 203/349 | 203 | +337.12 | 9 |
| +10s (primary) | 148/349 | 148 | +190.39 | 10 |
| +20s | 110/349 | 110 | +9.27 | 12 |
| +30s | 98/349 | 98 | -8.89 | 15 |
- 3:00 left: 72 trades, win 81%, P&L +39.76
- 2:00 left: 76 trades, win 89%, P&L +150.63

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.056, below 0 on 47/148
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
