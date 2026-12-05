# SAFE forward test (safe5)

Updated 2026-12-05 12:02 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 11/100 (no verdict) · research target 11/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 30 · settled: 30 · **trades at +10s: 11** · no trade (moved out of the 55-85c band or unconfirmed): 19
- Win rate **81.8%** vs break-even 74.7% (price paid + fee)
- **P&L after fees +10.64** at $10 a trade · per settled signal +0.35 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (6 blocks, used for the verdict): -1.81 to +3.74 · simple (diagnostic): -2.41 to +4.35
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +10.19

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 16/30 | 16 | +42.31 | 1 |
| +10s (primary) | 11/30 | 11 | +10.64 | 2 |
| +20s | 10/30 | 10 | +0.91 | 2 |
| +30s | 9/30 | 9 | -4.14 | 2 |
- 3:00 left: 8 trades, win 88%, P&L +14.36
- 2:00 left: 3 trades, win 67%, P&L -3.72

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.044, below 0 on 4/11
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
