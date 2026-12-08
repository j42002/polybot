# SAFE forward test (safe5)

Updated 2026-12-08 18:44 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 21/100 (no verdict) · research target 21/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 69 · settled: 69 · **trades at +10s: 21** · no trade (moved out of the 55-85c band or unconfirmed): 48
- Win rate **85.7%** vs break-even 76.2% (price paid + fee)
- **P&L after fees +27.37** at $10 a trade · per settled signal +0.40 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (14 blocks, used for the verdict): -0.58 to +3.19 · simple (diagnostic): -0.83 to +3.43
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +26.58

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 32/69 | 32 | +83.65 | 4 |
| +10s (primary) | 21/69 | 21 | +27.37 | 5 |
| +20s | 17/69 | 17 | +5.28 | 5 |
| +30s | 15/69 | 15 | -3.77 | 8 |
- 3:00 left: 14 trades, win 86%, P&L +17.85
- 2:00 left: 7 trades, win 86%, P&L +9.52

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.74s, max 1.4s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.046, below 0 on 8/21
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
