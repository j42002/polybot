# SAFE forward test (safe5)

Updated 2026-12-16 03:12 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 60/100 (no verdict) · research target 60/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 168 · settled: 168 · **trades at +10s: 60** · no trade (moved out of the 55-85c band or unconfirmed): 108
- Win rate **81.7%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +52.52** at $10 a trade · per settled signal +0.31 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (34 blocks, used for the verdict): -0.53 to +2.28 · simple (diagnostic): -0.51 to +2.26
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +50.27

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 87/168 | 87 | +148.57 | 5 |
| +10s (primary) | 60/168 | 60 | +52.52 | 6 |
| +20s | 47/168 | 47 | -15.99 | 6 |
| +30s | 41/168 | 41 | -27.79 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 30 trades, win 93%, P&L +72.28

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 18/60
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
