# SAFE forward test (safe5)

Updated 2026-12-23 22:03 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 117/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 297 · settled: 297 · **trades at +10s: 117** · no trade (moved out of the 55-85c band or unconfirmed): 180
- Win rate **85.5%** vs break-even 76.7% (price paid + fee)
- **P&L after fees +151.31** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (68 blocks, used for the verdict): +0.43 to +2.16 · simple (diagnostic): +0.40 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +147.03

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 164/297 | 164 | +291.14 | 7 |
| +10s (primary) | 117/297 | 117 | +151.31 | 8 |
| +20s | 86/297 | 86 | +3.72 | 10 |
| +30s | 78/297 | 78 | -11.78 | 13 |
- 3:00 left: 58 trades, win 78%, P&L +8.08
- 2:00 left: 59 trades, win 93%, P&L +143.23

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 41/117
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
