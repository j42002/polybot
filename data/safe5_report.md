# SAFE forward test (safe5)

Updated 2026-12-09 08:02 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 22/100 (no verdict) · research target 22/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 76 · settled: 76 · **trades at +10s: 22** · no trade (moved out of the 55-85c band or unconfirmed): 54
- Win rate **86.4%** vs break-even 75.6% (price paid + fee)
- **P&L after fees +33.66** at $10 a trade · per settled signal +0.44 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (15 blocks, used for the verdict): -0.32 to +3.38 · simple (diagnostic): -0.55 to +3.61
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +32.81

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 35/76 | 35 | +95.38 | 4 |
| +10s (primary) | 22/76 | 22 | +33.66 | 5 |
| +20s | 18/76 | 18 | +7.03 | 5 |
| +30s | 16/76 | 16 | -2.02 | 8 |
- 3:00 left: 14 trades, win 86%, P&L +17.85
- 2:00 left: 8 trades, win 88%, P&L +15.81

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.41s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 8/22
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
