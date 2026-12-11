# SAFE forward test (safe5)

Updated 2026-12-11 03:40 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 27/100 (no verdict) · research target 27/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 97 · settled: 97 · **trades at +10s: 27** · no trade (moved out of the 55-85c band or unconfirmed): 70
- Win rate **81.5%** vs break-even 75.7% (price paid + fee)
- **P&L after fees +26.91** at $10 a trade · per settled signal +0.28 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (19 blocks, used for the verdict): -0.97 to +2.96 · simple (diagnostic): -1.13 to +3.13
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +25.89

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 42/97 | 42 | +97.42 | 4 |
| +10s (primary) | 27/97 | 27 | +26.91 | 5 |
| +20s | 21/97 | 21 | -11.24 | 5 |
| +30s | 20/97 | 20 | -15.01 | 8 |
- 3:00 left: 18 trades, win 83%, P&L +21.24
- 2:00 left: 9 trades, win 78%, P&L +5.67

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.046, below 0 on 9/27
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
