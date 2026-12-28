# SAFE forward test (safe5)

Updated 2026-12-28 05:49 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 151/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 356 · settled: 356 · **trades at +10s: 151** · no trade (moved out of the 55-85c band or unconfirmed): 205
- Win rate **85.4%** vs break-even 76.3% (price paid + fee)
- **P&L after fees +201.79** at $10 a trade · per settled signal +0.57 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (87 blocks, used for the verdict): +0.55 to +2.13 · simple (diagnostic): +0.55 to +2.13
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +196.18

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 206/356 | 206 | +348.52 | 9 |
| +10s (primary) | 151/356 | 151 | +201.79 | 10 |
| +20s | 111/356 | 111 | +15.29 | 12 |
| +30s | 99/356 | 99 | -2.87 | 15 |
- 3:00 left: 73 trades, win 81%, P&L +43.57
- 2:00 left: 78 trades, win 90%, P&L +158.22

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 6 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.057, below 0 on 47/151
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
