# SAFE forward test (safe5)

Updated 2026-12-22 16:33 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 110/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 279 · settled: 279 · **trades at +10s: 110** · no trade (moved out of the 55-85c band or unconfirmed): 169
- Win rate **84.5%** vs break-even 76.5% (price paid + fee)
- **P&L after fees +132.26** at $10 a trade · per settled signal +0.47 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (65 blocks, used for the verdict): +0.29 to +2.11 · simple (diagnostic): +0.25 to +2.15
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +128.21

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 155/279 | 155 | +263.94 | 7 |
| +10s (primary) | 110/279 | 110 | +132.26 | 8 |
| +20s | 81/279 | 81 | -6.02 | 9 |
| +30s | 72/279 | 72 | -27.54 | 12 |
- 3:00 left: 55 trades, win 76%, P&L -0.11
- 2:00 left: 55 trades, win 93%, P&L +132.37

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 4 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 37/110
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
