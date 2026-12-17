# SAFE forward test (safe5)

Updated 2026-12-17 02:56 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 69/100 (no verdict) · research target 69/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 189 · settled: 189 · **trades at +10s: 69** · no trade (moved out of the 55-85c band or unconfirmed): 120
- Win rate **84.1%** vs break-even 75.8% (price paid + fee)
- **P&L after fees +85.90** at $10 a trade · per settled signal +0.45 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (40 blocks, used for the verdict): -0.01 to +2.50 · simple (diagnostic): +0.02 to +2.47
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +83.28

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 101/189 | 101 | +192.36 | 5 |
| +10s (primary) | 69/189 | 69 | +85.90 | 6 |
| +20s | 52/189 | 52 | -0.43 | 6 |
| +30s | 45/189 | 45 | -17.58 | 9 |
- 3:00 left: 35 trades, win 74%, P&L -2.86
- 2:00 left: 34 trades, win 94%, P&L +88.76

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.77s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.058, below 0 on 20/69
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
