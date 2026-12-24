# SAFE forward test (safe5)

Updated 2026-12-24 07:34 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 119/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 300 · settled: 300 · **trades at +10s: 119** · no trade (moved out of the 55-85c band or unconfirmed): 181
- Win rate **85.7%** vs break-even 76.8% (price paid + fee)
- **P&L after fees +155.81** at $10 a trade · per settled signal +0.52 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (70 blocks, used for the verdict): +0.46 to +2.16 · simple (diagnostic): +0.43 to +2.19
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +151.47

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 166/300 | 166 | +295.64 | 7 |
| +10s (primary) | 119/300 | 119 | +155.81 | 8 |
| +20s | 88/300 | 88 | +8.22 | 10 |
| +30s | 79/300 | 79 | -9.17 | 13 |
- 3:00 left: 60 trades, win 78%, P&L +12.58
- 2:00 left: 59 trades, win 93%, P&L +143.23

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.047, below 0 on 42/119
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
