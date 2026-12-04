# SAFE forward test (safe5)

Updated 2026-12-04 21:49 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 8/100 (no verdict) · research target 8/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 22 · settled: 22 · **trades at +10s: 8** · no trade (moved out of the 55-85c band or unconfirmed): 14
- Win rate **100.0%** vs break-even 77.1% (price paid + fee)
- **P&L after fees +24.93** at $10 a trade · per settled signal +1.13 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (5 blocks, used for the verdict): +2.55 to +3.68 · simple (diagnostic): +2.37 to +3.86
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +24.63

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 13/22 | 13 | +56.60 | 1 |
| +10s (primary) | 8/22 | 8 | +24.93 | 2 |
| +20s | 7/22 | 7 | +19.59 | 2 |
| +30s | 6/22 | 6 | +14.54 | 2 |
- 3:00 left: 6 trades, win 100%, P&L +18.32
- 2:00 left: 2 trades, win 100%, P&L +6.61

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.044, below 0 on 3/8
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
