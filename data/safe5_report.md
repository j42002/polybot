# SAFE forward test (safe5)

Updated 2026-12-30 23:16 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 168/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 388 · settled: 388 · **trades at +10s: 168** · no trade (moved out of the 55-85c band or unconfirmed): 220
- Win rate **85.7%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +244.03** at $10 a trade · per settled signal +0.63 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (97 blocks, used for the verdict): +0.70 to +2.21 · simple (diagnostic): +0.70 to +2.20
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +237.66

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 228/388 | 228 | +413.54 | 11 |
| +10s (primary) | 168/388 | 168 | +244.03 | 13 |
| +20s | 119/388 | 119 | +33.06 | 15 |
| +30s | 102/388 | 102 | -9.32 | 18 |
- 3:00 left: 79 trades, win 81%, P&L +49.34
- 2:00 left: 89 trades, win 90%, P&L +194.69

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 48/168
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
