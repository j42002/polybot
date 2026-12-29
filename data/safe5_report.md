# SAFE forward test (safe5)

Updated 2026-12-29 17:43 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 160/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 375 · settled: 375 · **trades at +10s: 160** · no trade (moved out of the 55-85c band or unconfirmed): 215
- Win rate **85.6%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +226.87** at $10 a trade · per settled signal +0.60 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (93 blocks, used for the verdict): +0.64 to +2.19 · simple (diagnostic): +0.65 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +220.84

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 218/375 | 218 | +388.94 | 10 |
| +10s (primary) | 160/375 | 160 | +226.87 | 12 |
| +20s | 116/375 | 116 | +37.45 | 14 |
| +30s | 100/375 | 100 | -1.12 | 17 |
- 3:00 left: 76 trades, win 82%, P&L +53.53
- 2:00 left: 84 trades, win 89%, P&L +173.34

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 7 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 47/160
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
