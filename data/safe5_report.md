# SAFE forward test (safe5)

Updated 2026-12-10 03:00 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 25/100 (no verdict) · research target 25/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 90 · settled: 90 · **trades at +10s: 25** · no trade (moved out of the 55-85c band or unconfirmed): 65
- Win rate **84.0%** vs break-even 76.0% (price paid + fee)
- **P&L after fees +29.30** at $10 a trade · per settled signal +0.33 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (17 blocks, used for the verdict): -0.68 to +3.02 · simple (diagnostic): -0.88 to +3.23
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +28.36

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 39/90 | 39 | +94.29 | 4 |
| +10s (primary) | 25/90 | 25 | +29.30 | 5 |
| +20s | 20/90 | 20 | -0.85 | 5 |
| +30s | 19/90 | 19 | -4.62 | 8 |
- 3:00 left: 17 trades, win 82%, P&L +13.49
- 2:00 left: 8 trades, win 88%, P&L +15.81

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.046, below 0 on 8/25
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
