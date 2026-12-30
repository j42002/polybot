# SAFE forward test (safe5)

Updated 2026-12-30 03:15 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 163/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 380 · settled: 379 · **trades at +10s: 163** · no trade (moved out of the 55-85c band or unconfirmed): 216
- Win rate **85.9%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +238.50** at $10 a trade · per settled signal +0.63 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (95 blocks, used for the verdict): +0.70 to +2.23 · simple (diagnostic): +0.71 to +2.22
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +232.34

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 222/380 | 221 | +400.57 | 11 |
| +10s (primary) | 164/380 | 163 | +238.50 | 13 |
| +20s | 117/380 | 117 | +41.26 | 15 |
| +30s | 100/380 | 100 | -1.12 | 18 |
- 3:00 left: 76 trades, win 82%, P&L +53.53
- 2:00 left: 87 trades, win 90%, P&L +184.97

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 47/163
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
