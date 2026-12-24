# SAFE forward test (safe5)

Updated 2026-12-24 18:59 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 122/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 306 · settled: 306 · **trades at +10s: 122** · no trade (moved out of the 55-85c band or unconfirmed): 184
- Win rate **86.1%** vs break-even 76.6% (price paid + fee)
- **P&L after fees +168.40** at $10 a trade · per settled signal +0.55 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (72 blocks, used for the verdict): +0.54 to +2.22 · simple (diagnostic): +0.52 to +2.25
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +163.92

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 170/306 | 170 | +313.51 | 7 |
| +10s (primary) | 122/306 | 122 | +168.40 | 8 |
| +20s | 89/306 | 89 | +11.15 | 10 |
| +30s | 80/306 | 80 | -7.15 | 13 |
- 3:00 left: 62 trades, win 79%, P&L +20.12
- 2:00 left: 60 trades, win 93%, P&L +148.28

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 42/122
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
