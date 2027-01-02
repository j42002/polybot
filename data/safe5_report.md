# SAFE forward test (safe5)

Updated 2027-01-02 12:13 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 187/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 419 · settled: 419 · **trades at +10s: 187** · no trade (moved out of the 55-85c band or unconfirmed): 232
- Win rate **85.6%** vs break-even 75.9% (price paid + fee)
- **P&L after fees +266.26** at $10 a trade · per settled signal +0.64 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (110 blocks, used for the verdict): +0.71 to +2.14 · simple (diagnostic): +0.71 to +2.14
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +259.16

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 249/419 | 249 | +428.03 | 11 |
| +10s (primary) | 187/419 | 187 | +266.26 | 13 |
| +20s | 130/419 | 130 | +40.25 | 15 |
| +30s | 112/419 | 112 | -5.03 | 19 |
- 3:00 left: 87 trades, win 82%, P&L +62.60
- 2:00 left: 100 trades, win 89%, P&L +203.66

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.74s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 53/187
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
