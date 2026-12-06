# SAFE forward test (safe5)

Updated 2026-12-06 18:22 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 12/100 (no verdict) · research target 12/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 45 · settled: 45 · **trades at +10s: 12** · no trade (moved out of the 55-85c band or unconfirmed): 33
- Win rate **83.3%** vs break-even 74.3% (price paid + fee)
- **P&L after fees +15.25** at $10 a trade · per settled signal +0.34 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (7 blocks, used for the verdict): -1.31 to +3.85 · simple (diagnostic): -1.87 to +4.41
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +14.75

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 19/45 | 19 | +54.74 | 4 |
| +10s (primary) | 12/45 | 12 | +15.25 | 5 |
| +20s | 10/45 | 10 | +0.91 | 5 |
| +30s | 9/45 | 9 | -4.14 | 7 |
- 3:00 left: 8 trades, win 88%, P&L +14.36
- 2:00 left: 4 trades, win 75%, P&L +0.89

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.71s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 4/12
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
