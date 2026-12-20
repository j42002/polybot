# SAFE forward test (safe5)

Updated 2026-12-20 13:36 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 95/100 (no verdict) · research target 95/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 242 · settled: 242 · **trades at +10s: 95** · no trade (moved out of the 55-85c band or unconfirmed): 147
- Win rate **84.2%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +119.45** at $10 a trade · per settled signal +0.49 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (56 blocks, used for the verdict): +0.23 to +2.28 · simple (diagnostic): +0.22 to +2.30
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +115.84

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 133/242 | 133 | +221.80 | 6 |
| +10s (primary) | 95/242 | 95 | +119.45 | 7 |
| +20s | 69/242 | 69 | -6.50 | 8 |
| +30s | 61/242 | 61 | -25.71 | 11 |
- 3:00 left: 45 trades, win 76%, P&L +1.81
- 2:00 left: 50 trades, win 92%, P&L +117.64

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 27/95
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
