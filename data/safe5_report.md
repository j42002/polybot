# SAFE forward test (safe5)

Updated 2026-12-08 07:21 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 19/100 (no verdict) · research target 19/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 63 · settled: 63 · **trades at +10s: 19** · no trade (moved out of the 55-85c band or unconfirmed): 44
- Win rate **84.2%** vs break-even 75.7% (price paid + fee)
- **P&L after fees +22.74** at $10 a trade · per settled signal +0.36 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (12 blocks, used for the verdict): -0.89 to +3.29 · simple (diagnostic): -1.16 to +3.55
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +22.00

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 29/63 | 29 | +72.18 | 4 |
| +10s (primary) | 19/63 | 19 | +22.74 | 5 |
| +20s | 17/63 | 17 | +5.28 | 5 |
| +30s | 15/63 | 15 | -3.77 | 8 |
- 3:00 left: 14 trades, win 86%, P&L +17.85
- 2:00 left: 5 trades, win 80%, P&L +4.89

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.74s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.044, below 0 on 8/19
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
