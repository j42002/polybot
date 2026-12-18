# SAFE forward test (safe5)

Updated 2026-12-18 13:06 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 76/100 (no verdict) · research target 76/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 208 · settled: 208 · **trades at +10s: 76** · no trade (moved out of the 55-85c band or unconfirmed): 132
- Win rate **85.5%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +104.87** at $10 a trade · per settled signal +0.50 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (46 blocks, used for the verdict): +0.23 to +2.53 · simple (diagnostic): +0.26 to +2.50
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +102.02

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 111/208 | 111 | +206.19 | 5 |
| +10s (primary) | 76/208 | 76 | +104.87 | 6 |
| +20s | 57/208 | 57 | +11.41 | 7 |
| +30s | 50/208 | 50 | -5.74 | 10 |
- 3:00 left: 37 trades, win 76%, P&L +1.22
- 2:00 left: 39 trades, win 95%, P&L +103.65

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 23/76
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
