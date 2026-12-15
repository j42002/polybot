# SAFE forward test (safe5)

Updated 2026-12-15 14:52 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 59/100 (no verdict) · research target 59/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 163 · settled: 163 · **trades at +10s: 59** · no trade (moved out of the 55-85c band or unconfirmed): 104
- Win rate **81.4%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +48.52** at $10 a trade · per settled signal +0.30 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (34 blocks, used for the verdict): -0.60 to +2.25 · simple (diagnostic): -0.58 to +2.22
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +46.31

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 85/163 | 85 | +139.74 | 5 |
| +10s (primary) | 59/163 | 59 | +48.52 | 6 |
| +20s | 47/163 | 47 | -15.99 | 6 |
| +30s | 41/163 | 41 | -27.79 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 29 trades, win 93%, P&L +68.28

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 18/59
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
