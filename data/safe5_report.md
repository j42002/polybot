# SAFE forward test (safe5)

Updated 2026-12-17 20:01 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 71/100 (no verdict) · research target 71/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 197 · settled: 196 · **trades at +10s: 71** · no trade (moved out of the 55-85c band or unconfirmed): 125
- Win rate **84.5%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +89.41** at $10 a trade · per settled signal +0.46 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (42 blocks, used for the verdict): +0.04 to +2.48 · simple (diagnostic): +0.07 to +2.45
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +86.74

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 105/197 | 105 | +189.23 | 5 |
| +10s (primary) | 71/197 | 71 | +89.41 | 6 |
| +20s | 54/197 | 54 | +3.08 | 6 |
| +30s | 47/197 | 47 | -14.07 | 9 |
- 3:00 left: 35 trades, win 74%, P&L -2.86
- 2:00 left: 36 trades, win 94%, P&L +92.27

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 22/71
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
