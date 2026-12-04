# SAFE forward test (safe5)

Updated 2026-12-04 01:55 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 1/100 (no verdict) · research target 1/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 10 · settled: 10 · **trades at +10s: 1** · no trade (moved out of the 55-85c band or unconfirmed): 9
- Win rate **100.0%** vs break-even 73.9% (price paid + fee)
- **P&L after fees +3.62** at $10 a trade · per settled signal +0.36 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (1 blocks, used for the verdict): -inf to +inf · simple (diagnostic): -inf to +inf
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +3.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 5/10 | 5 | +20.54 | 1 |
| +10s (primary) | 1/10 | 1 | +3.62 | 2 |
| +20s | 1/10 | 1 | +1.62 | 2 |
| +30s | 1/10 | 1 | +1.62 | 2 |
- 3:00 left: 1 trades, win 100%, P&L +3.62

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.19s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 0/1
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
