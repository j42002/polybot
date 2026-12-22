# SAFE forward test (safe5)

Updated 2026-12-22 11:48 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 109/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 278 · settled: 278 · **trades at +10s: 109** · no trade (moved out of the 55-85c band or unconfirmed): 169
- Win rate **84.4%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +130.51** at $10 a trade · per settled signal +0.47 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (64 blocks, used for the verdict): +0.28 to +2.12 · simple (diagnostic): +0.24 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +126.48

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 154/278 | 154 | +258.66 | 7 |
| +10s (primary) | 109/278 | 109 | +130.51 | 8 |
| +20s | 80/278 | 80 | -7.77 | 9 |
| +30s | 71/278 | 71 | -29.29 | 12 |
- 3:00 left: 54 trades, win 76%, P&L -1.86
- 2:00 left: 55 trades, win 93%, P&L +132.37

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 36/109
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
