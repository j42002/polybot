# SAFE forward test (safe5)

Updated 2026-12-11 00:49 UTC. PAPER ONLY, log-only, no tickets. Rules frozen in lab/safe/PREREG_DRAFT.md.

**Verdict: NOT JUDGED (need 300 trades).** Screening look 26/100 (no verdict) · research target 26/300. The verdict uses only the first 300 trades in time order.

- Signals seen: 96 · settled: 96 · **trades at +10s: 26** · no trade (moved out of the 55-85c band or unconfirmed): 70
- Win rate **80.8%** vs break-even 76.4% (price paid + fee)
- **P&L after fees +19.16** at $10 a trade · per settled signal +0.20 (no-trades count as $0)
- 95% range per trade, clustered by 4-hour block (18 blocks, used for the verdict): -1.23 to +2.71 · simple (diagnostic): -1.41 to +2.89
- Max drawdown -20.58 · fee 0.11 sensitivity (not judged): +18.20

## Every delay graded on its own (diagnostic; the primary stays +10s)

| Simulated tap | Still buyable | Settled trades | P&L ($10 each) | Unconfirmed |
|---|---|---|---|---|
| +5s | 41/96 | 41 | +89.67 | 4 |
| +10s (primary) | 26/96 | 26 | +19.16 | 5 |
| +20s | 21/96 | 21 | -11.24 | 5 |
| +30s | 20/96 | 20 | -15.01 | 8 |
- 3:00 left: 17 trades, win 82%, P&L +13.49
- 2:00 left: 9 trades, win 78%, P&L +5.67

## Data health

- Stale signals rejected (seen >10s after logging): 0 · signal lag median 0.76s, max 1.43s
- Market lookup failed: 1 · duplicate markets: 0
- Model edge at the +10s entry price (diagnostic only; the 4c edge rule applies at the signal): median +0.046, below 0 on 9/26
- Quote availability is not proof that $10 could be filled: ask size is logged, its units are not verified.
