# SAFE forward test (safe5)

Updated 2026-12-16 11:45 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 63/100 (no verdict) · research target 63/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 175 · settled: 175 · **trades at +10s: 63** · no trade (moved out of the 55-85c band or unconfirmed): 112
- Win rate **82.5%** vs break-even 75.6% (price paid + fee)
- **P&L after fees +67.24** at $10 a trade · per settled signal +0.38 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (36 blocks, used for the verdict): -0.30 to +2.43 · simple (diagnostic): -0.27 to +2.40
- Max drawdown -35.53 · fee 0.11 sensitivity (not judged): +64.84

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 91/175 | 91 | +168.34 | 5 |
| +10s (primary) | 63/175 | 63 | +67.24 | 6 |
| +20s | 48/175 | 48 | -10.71 | 6 |
| +30s | 41/175 | 41 | -27.79 | 9 |
- 3:00 left: 31 trades, win 71%, P&L -15.15
- 2:00 left: 32 trades, win 94%, P&L +82.39

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 2 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.054, below 0 on 18/63
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
