# SAFE forward test (safe5)

Updated 2026-12-09 22:16 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 24/100 (no verdict) · research target 24/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 87 · settled: 86 · **trades at +10s: 24** · no trade (moved out of the 55-85c band or unconfirmed): 62
- Win rate **87.5%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +39.49** at $10 a trade · per settled signal +0.46 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (17 blocks, used for the verdict): -0.05 to +3.34 · simple (diagnostic): -0.27 to +3.56
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +38.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 38/87 | 37 | +101.21 | 4 |
| +10s (primary) | 25/87 | 24 | +39.49 | 5 |
| +20s | 20/87 | 19 | +9.34 | 5 |
| +30s | 19/87 | 18 | +5.57 | 8 |
- 3:00 left: 16 trades, win 88%, P&L +23.68
- 2:00 left: 8 trades, win 88%, P&L +15.81

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.75s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 8/24
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
