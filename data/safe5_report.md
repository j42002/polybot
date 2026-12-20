# SAFE forward test (safe5)

Updated 2026-12-20 04:05 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 91/100 (no verdict) · research target 91/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 237 · settled: 237 · **trades at +10s: 91** · no trade (moved out of the 55-85c band or unconfirmed): 146
- Win rate **84.6%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +119.95** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (54 blocks, used for the verdict): +0.27 to +2.36 · simple (diagnostic): +0.26 to +2.37
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +116.48

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 129/237 | 129 | +222.30 | 6 |
| +10s (primary) | 91/237 | 91 | +119.95 | 7 |
| +20s | 66/237 | 66 | +0.14 | 8 |
| +30s | 59/237 | 59 | -17.05 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 46 trades, win 93%, P&L +118.14

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.061, below 0 on 26/91
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
