# SAFE forward test (safe5)

Updated 2026-12-31 17:22 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 175/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 401 · settled: 401 · **trades at +10s: 175** · no trade (moved out of the 55-85c band or unconfirmed): 226
- Win rate **85.7%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +253.41** at $10 a trade · per settled signal +0.63 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (101 blocks, used for the verdict): +0.71 to +2.19 · simple (diagnostic): +0.72 to +2.18
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +246.78

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 235/401 | 235 | +422.81 | 11 |
| +10s (primary) | 175/401 | 175 | +253.41 | 13 |
| +20s | 123/401 | 123 | +31.57 | 15 |
| +30s | 106/401 | 106 | -10.81 | 19 |
- 3:00 left: 84 trades, win 81%, P&L +52.79
- 2:00 left: 91 trades, win 90%, P&L +200.62

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 51/175
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
