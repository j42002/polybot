# SAFE forward test (safe5)

Updated 2026-12-04 10:27 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 4/100 (no verdict) · research target 4/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 15 · settled: 15 · **trades at +10s: 4** · no trade (moved out of the 55-85c band or unconfirmed): 11
- Win rate **100.0%** vs break-even 77.2% (price paid + fee)
- **P&L after fees +12.28** at $10 a trade · per settled signal +0.82 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (3 blocks, used for the verdict): +1.97 to +4.17 · simple (diagnostic): +2.15 to +3.99
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +12.13

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 8/15 | 8 | +30.63 | 1 |
| +10s (primary) | 4/15 | 4 | +12.28 | 2 |
| +20s | 3/15 | 3 | +6.28 | 2 |
| +30s | 3/15 | 3 | +6.28 | 2 |
- 3:00 left: 3 trades, win 100%, P&L +8.28
- 2:00 left: 1 trades, win 100%, P&L +4.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.33s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.052, below 0 on 2/4
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
