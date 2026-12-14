# SAFE forward test (safe5)

Updated 2026-12-14 02:48 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 54/100 (no verdict) · research target 54/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 146 · settled: 146 · **trades at +10s: 54** · no trade (moved out of the 55-85c band or unconfirmed): 92
- Win rate **79.6%** vs break-even 76.1% (price paid + fee)
- **P&L after fees +31.83** at $10 a trade · per settled signal +0.22 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (30 blocks, used for the verdict): -0.95 to +2.13 · simple (diagnostic): -0.92 to +2.10
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +29.80

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 76/146 | 76 | +119.53 | 5 |
| +10s (primary) | 54/146 | 54 | +31.83 | 6 |
| +20s | 44/146 | 44 | -24.47 | 6 |
| +30s | 38/146 | 38 | -37.10 | 9 |
- 3:00 left: 30 trades, win 70%, P&L -19.76
- 2:00 left: 24 trades, win 92%, P&L +51.59

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.79s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 17/54
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
