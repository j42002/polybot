# SAFE forward test (safe5)

Updated 2026-12-24 11:22 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 121/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 303 · settled: 303 · **trades at +10s: 121** · no trade (moved out of the 55-85c band or unconfirmed): 182
- Win rate **86.0%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +163.35** at $10 a trade · per settled signal +0.54 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (71 blocks, used for the verdict): +0.51 to +2.19 · simple (diagnostic): +0.48 to +2.22
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +158.92

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 168/303 | 168 | +303.18 | 7 |
| +10s (primary) | 121/303 | 121 | +163.35 | 8 |
| +20s | 89/303 | 89 | +11.15 | 10 |
| +30s | 80/303 | 80 | -7.15 | 13 |
- 3:00 left: 62 trades, win 79%, P&L +20.12
- 2:00 left: 59 trades, win 93%, P&L +143.23

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.047, below 0 on 42/121
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
