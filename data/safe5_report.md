# SAFE forward test (safe5)

Updated 2026-12-28 14:23 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 153/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 360 · settled: 360 · **trades at +10s: 153** · no trade (moved out of the 55-85c band or unconfirmed): 207
- Win rate **85.0%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +197.52** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (88 blocks, used for the verdict): +0.49 to +2.09 · simple (diagnostic): +0.49 to +2.09
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +191.81

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 209/360 | 209 | +348.65 | 9 |
| +10s (primary) | 153/360 | 153 | +197.52 | 11 |
| +20s | 112/360 | 112 | +21.31 | 13 |
| +30s | 99/360 | 99 | -2.87 | 16 |
- 3:00 left: 73 trades, win 81%, P&L +43.57
- 2:00 left: 80 trades, win 89%, P&L +153.95

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 47/153
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
