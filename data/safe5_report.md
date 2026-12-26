# SAFE forward test (safe5)

Updated 2026-12-26 06:13 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 100/100 (no verdict) · research target 134/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 326 · settled: 326 · **trades at +10s: 134** · no trade (moved out of the 55-85c band or unconfirmed): 192
- Win rate **85.8%** vs break-even 76.5% (price paid + fee)
- **P&L after fees +183.85** at $10 a trade · per settled signal +0.56 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (79 blocks, used for the verdict): +0.53 to +2.22 · simple (diagnostic): +0.54 to +2.20
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +178.90

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 185/326 | 185 | +340.93 | 8 |
| +10s (primary) | 134/326 | 134 | +183.85 | 9 |
| +20s | 98/326 | 98 | +9.77 | 11 |
| +30s | 87/326 | 87 | -17.26 | 14 |
- 3:00 left: 68 trades, win 79%, P&L +26.76
- 2:00 left: 66 trades, win 92%, P&L +157.09

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 5 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.053, below 0 on 46/134
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
