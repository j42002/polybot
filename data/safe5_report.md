# SAFE forward test (safe5)

Updated 2026-12-09 19:25 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 23/100 (no verdict) · research target 23/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 85 · settled: 85 · **trades at +10s: 23** · no trade (moved out of the 55-85c band or unconfirmed): 62
- Win rate **87.0%** vs break-even 75.5% (price paid + fee)
- **P&L after fees +37.47** at $10 a trade · per settled signal +0.44 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (16 blocks, used for the verdict): -0.14 to +3.40 · simple (diagnostic): -0.37 to +3.62
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +36.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 36/85 | 36 | +99.19 | 4 |
| +10s (primary) | 23/85 | 23 | +37.47 | 5 |
| +20s | 19/85 | 19 | +9.34 | 5 |
| +30s | 18/85 | 18 | +5.57 | 8 |
- 3:00 left: 15 trades, win 87%, P&L +21.66
- 2:00 left: 8 trades, win 88%, P&L +15.81

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 8/23
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
