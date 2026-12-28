# SAFE forward test (safe5)

Updated 2026-12-28 03:55 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 150/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 354 · settled: 354 · **trades at +10s: 150** · no trade (moved out of the 55-85c band or unconfirmed): 204
- Win rate **85.3%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +197.98** at $10 a trade · per settled signal +0.56 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (86 blocks, used for the verdict): +0.52 to +2.12 · simple (diagnostic): +0.52 to +2.12
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +192.41

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 205/354 | 205 | +344.71 | 9 |
| +10s (primary) | 150/354 | 150 | +197.98 | 10 |
| +20s | 111/354 | 111 | +15.29 | 12 |
| +30s | 99/354 | 99 | -2.87 | 15 |
- 3:00 left: 72 trades, win 81%, P&L +39.76
- 2:00 left: 78 trades, win 90%, P&L +158.22

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.057, below 0 on 47/150
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
