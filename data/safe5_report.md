# SAFE forward test (safe5)

Updated 2026-12-26 16:41 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 138/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 332 · settled: 332 · **trades at +10s: 138** · no trade (moved out of the 55-85c band or unconfirmed): 194
- Win rate **84.8%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +170.61** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (79 blocks, used for the verdict): +0.39 to +2.08 · simple (diagnostic): +0.39 to +2.08
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +165.48

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 190/332 | 190 | +329.65 | 8 |
| +10s (primary) | 138/332 | 138 | +170.61 | 9 |
| +20s | 101/332 | 101 | -6.40 | 11 |
| +30s | 89/332 | 89 | -23.21 | 14 |
- 3:00 left: 68 trades, win 79%, P&L +26.76
- 2:00 left: 70 trades, win 90%, P&L +143.85

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 46/138
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
