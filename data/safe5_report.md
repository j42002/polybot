# SAFE forward test (safe5)

Updated 2026-12-21 04:24 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 99/100 (no verdict) · research target 99/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 251 · settled: 251 · **trades at +10s: 99** · no trade (moved out of the 55-85c band or unconfirmed): 152
- Win rate **84.8%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +129.76** at $10 a trade · per settled signal +0.52 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (59 blocks, used for the verdict): +0.32 to +2.30 · simple (diagnostic): +0.31 to +2.31
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +126.03

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 139/251 | 139 | +241.44 | 6 |
| +10s (primary) | 99/251 | 99 | +129.76 | 7 |
| +20s | 71/251 | 71 | -3.00 | 8 |
| +30s | 63/251 | 63 | -22.21 | 11 |
- 3:00 left: 46 trades, win 76%, P&L +6.01
- 2:00 left: 53 trades, win 92%, P&L +123.75

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.78s, max 1.43s
- Market lookup failed: 3 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 29/99
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
