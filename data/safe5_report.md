# SAFE forward test (safe5)

Updated 2027-01-02 04:36 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 185/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 417 · settled: 417 · **trades at +10s: 185** · no trade (moved out of the 55-85c band or unconfirmed): 232
- Win rate **85.4%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +256.80** at $10 a trade · per settled signal +0.62 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (108 blocks, used for the verdict): +0.67 to +2.11 · simple (diagnostic): +0.67 to +2.11
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +249.80

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 247/417 | 247 | +418.57 | 11 |
| +10s (primary) | 185/417 | 185 | +256.80 | 13 |
| +20s | 129/417 | 129 | +34.23 | 15 |
| +30s | 111/417 | 111 | -11.59 | 19 |
- 3:00 left: 87 trades, win 82%, P&L +62.60
- 2:00 left: 98 trades, win 89%, P&L +194.20

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.74s, max 1.43s
- Market lookup failed: 8 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.062, below 0 on 53/185
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
