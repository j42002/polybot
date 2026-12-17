# SAFE forward test (safe5)

Updated 2026-12-17 22:52 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 72/100 (no verdict) · research target 72/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 198 · settled: 198 · **trades at +10s: 72** · no trade (moved out of the 55-85c band or unconfirmed): 126
- Win rate **84.7%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +95.18** at $10 a trade · per settled signal +0.48 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (43 blocks, used for the verdict): +0.11 to +2.53 · simple (diagnostic): +0.14 to +2.50
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +92.45

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 106/198 | 106 | +195.00 | 5 |
| +10s (primary) | 72/198 | 72 | +95.18 | 6 |
| +20s | 55/198 | 55 | +6.35 | 6 |
| +30s | 48/198 | 48 | -10.80 | 9 |
- 3:00 left: 35 trades, win 74%, P&L -2.86
- 2:00 left: 37 trades, win 95%, P&L +98.04

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 22/72
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
