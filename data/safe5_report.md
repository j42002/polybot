# SAFE forward test (safe5)

Updated 2026-12-13 17:19 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 53/100 (no verdict) · research target 53/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 142 · settled: 142 · **trades at +10s: 53** · no trade (moved out of the 55-85c band or unconfirmed): 89
- Win rate **81.1%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +42.13** at $10 a trade · per settled signal +0.30 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (30 blocks, used for the verdict): -0.59 to +2.18 · simple (diagnostic): -0.69 to +2.28
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +40.15

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 73/142 | 73 | +123.52 | 5 |
| +10s (primary) | 53/142 | 53 | +42.13 | 6 |
| +20s | 43/142 | 43 | -14.18 | 6 |
| +30s | 37/142 | 37 | -26.81 | 9 |
- 3:00 left: 29 trades, win 72%, P&L -9.46
- 2:00 left: 24 trades, win 92%, P&L +51.59

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 17/53
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
