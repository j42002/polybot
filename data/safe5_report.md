# SAFE forward test (safe5)

Updated 2026-12-12 20:26 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 39/100 (no verdict) · research target 39/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 121 · settled: 121 · **trades at +10s: 39** · no trade (moved out of the 55-85c band or unconfirmed): 82
- Win rate **76.9%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +10.85** at $10 a trade · per settled signal +0.09 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (25 blocks, used for the verdict): -1.29 to +1.85 · simple (diagnostic): -1.60 to +2.16
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +9.38

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 56/121 | 56 | +88.87 | 4 |
| +10s (primary) | 39/121 | 39 | +10.85 | 5 |
| +20s | 31/121 | 31 | -37.18 | 5 |
| +30s | 27/121 | 27 | -37.81 | 8 |
- 3:00 left: 25 trades, win 72%, P&L -11.15
- 2:00 left: 14 trades, win 86%, P&L +22.00

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.8s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.047, below 0 on 12/39
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
