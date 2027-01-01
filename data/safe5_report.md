# SAFE forward test (safe5)

Updated 2027-01-01 00:02 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 176/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 405 · settled: 405 · **trades at +10s: 176** · no trade (moved out of the 55-85c band or unconfirmed): 229
- Win rate **85.8%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +257.61** at $10 a trade · per settled signal +0.64 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (102 blocks, used for the verdict): +0.73 to +2.20 · simple (diagnostic): +0.73 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +250.93

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 237/405 | 237 | +429.62 | 11 |
| +10s (primary) | 176/405 | 176 | +257.61 | 13 |
| +20s | 123/405 | 123 | +31.57 | 15 |
| +30s | 106/405 | 106 | -10.81 | 19 |
- 3:00 left: 84 trades, win 81%, P&L +52.79
- 2:00 left: 92 trades, win 90%, P&L +204.82

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 51/176
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
