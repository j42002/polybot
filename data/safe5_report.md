# SAFE forward test (safe5)

Updated 2026-12-29 12:57 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 158/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 371 · settled: 371 · **trades at +10s: 158** · no trade (moved out of the 55-85c band or unconfirmed): 213
- Win rate **85.4%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +217.98** at $10 a trade · per settled signal +0.59 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (91 blocks, used for the verdict): +0.60 to +2.16 · simple (diagnostic): +0.60 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +212.04

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 215/371 | 215 | +371.88 | 10 |
| +10s (primary) | 158/371 | 158 | +217.98 | 12 |
| +20s | 114/371 | 114 | +28.56 | 14 |
| +30s | 99/371 | 99 | -2.87 | 17 |
- 3:00 left: 75 trades, win 81%, P&L +51.78
- 2:00 left: 83 trades, win 89%, P&L +166.20

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 7 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 47/158
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
