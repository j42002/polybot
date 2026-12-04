# SAFE forward test (safe5)

Updated 2026-12-04 07:36 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 2/100 (no verdict) · research target 2/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 13 · settled: 13 · **trades at +10s: 2** · no trade (moved out of the 55-85c band or unconfirmed): 11
- Win rate **100.0%** vs break-even 73.0% (price paid + fee)
- **P&L after fees +7.62** at $10 a trade · per settled signal +0.59 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (2 blocks, used for the verdict): +3.44 to +4.18 · simple (diagnostic): +3.44 to +4.18
- Max drawdown -0.00 · fee 0.11 sensitivity (not judged): +7.54

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 6/13 | 6 | +24.54 | 1 |
| +10s (primary) | 2/13 | 2 | +7.62 | 2 |
| +20s | 1/13 | 1 | +1.62 | 2 |
| +30s | 1/13 | 1 | +1.62 | 2 |
- 3:00 left: 1 trades, win 100%, P&L +3.62
- 2:00 left: 1 trades, win 100%, P&L +4.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.7s, max 1.19s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.102, below 0 on 0/2
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
