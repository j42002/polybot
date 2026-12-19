# SAFE forward test (safe5)

Updated 2026-12-19 08:08 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 82/100 (no verdict) · research target 82/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 221 · settled: 221 · **trades at +10s: 82** · no trade (moved out of the 55-85c band or unconfirmed): 139
- Win rate **85.4%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +111.92** at $10 a trade · per settled signal +0.51 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (49 blocks, used for the verdict): +0.25 to +2.48 · simple (diagnostic): +0.28 to +2.45
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +108.85

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 118/221 | 118 | +202.89 | 6 |
| +10s (primary) | 82/221 | 82 | +111.92 | 7 |
| +20s | 61/221 | 61 | +8.38 | 8 |
| +30s | 54/221 | 54 | -8.77 | 11 |
- 3:00 left: 40 trades, win 75%, P&L -2.22
- 2:00 left: 42 trades, win 95%, P&L +114.14

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 25/82
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
