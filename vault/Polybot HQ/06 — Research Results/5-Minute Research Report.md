---
polybot_auto: true
updated: 2026-12-18 16:55 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-18 16:55 UTC | 30460 checkpoints logged | 28583 graded | 6197 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6149 settled rounds observed · 833 alerts (817 delivered) · **215 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5871 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 589
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1579 on 6149 rounds -> model sharper
3. **Simulated profit after fees:** -198.22 on 215 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.50 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 215 trades at the live 0.11 coefficient -216.76 · zero fee -80.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 408/817 · 10s 368/817 · 20s 309/817 · 30s 215/817
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 588 runs, stalls over 5s 59/970042 loops, longest BTC price gap 21.8s · checks with no market quote 1767/30188 (book fallback used 10994) · bad close samples 124 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 215/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 215/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 503/816 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 215 tickets at every delay (right 92/215): 5s -267.54 · 10s -273.81 · 20s -267.35 · 30s -198.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5371 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5331 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+148.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 5334 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+93.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2623 | 44.1% | 37.9% | +0.063 | +0.046 to +0.080 | $+1644.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 998 | 63.6% | 50.6% | +0.130 | +0.101 to +0.160 | $+1300.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2091 -> **model is sharper**

## 3:30 left (5664 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5611 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+756.11 | PASSES |
| Lean (bet the side BTC is on now) | 5617 | 72.7% | 72.0% | +0.006 | -0.005 to +0.018 | $+352.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3207 | 36.9% | 32.4% | +0.045 | +0.030 to +0.060 | $+1442.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 603 | 62.9% | 51.0% | +0.118 | +0.081 to +0.156 | $+713.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1879 -> **model is sharper**

## 3:00 left (5744 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5663 | 66.2% | 63.6% | +0.025 | +0.015 to +0.036 | $+1436.74 | PASSES |
| Lean (bet the side BTC is on now) | 5671 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+259.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3596 | 31.7% | 27.8% | +0.039 | +0.026 to +0.051 | $+1387.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 209 | 84.2% | 72.3% | +0.119 | +0.069 to +0.169 | $+248.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1683 -> **model is sharper**

## 2:00 left (5931 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5535 | 61.8% | 59.5% | +0.023 | +0.013 to +0.032 | $+1258.23 | PASSES |
| Lean (bet the side BTC is on now) | 5446 | 82.4% | 80.2% | +0.021 | +0.012 to +0.031 | $+1158.21 | PASSES |
| Edge (model beats the ask by 3c+) | 4446 | 21.3% | 19.4% | +0.019 | +0.009 to +0.029 | $+847.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 158 | 91.8% | 72.9% | +0.189 | +0.145 to +0.233 | $+298.29 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1283 -> **model is sharper**

## 1:00 left (5873 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4377 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1276.91 | PASSES |
| Lean (bet the side BTC is on now) | 3628 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1781.72 | PASSES |
| Edge (model beats the ask by 3c+) | 5172 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1570.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6163, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6162, bias $-2.55, sd $31.93 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6932 | 3550 | 55% | 57% |
| 60%-70% | 6422 | 3882 | 65% | 70% |
| 70%-80% | 5103 | 3455 | 75% | 83% |
| 80%-90% | 10115 | 4626 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6149 | 28403 | 0.1542 | 0.1579 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6197 (6149 with decision logging, v16+)
- Markets with a signal: 1796
- Alerts attempted: 833 · delivered: 817 · delivery failed: 16
- Simulated fills (quote available, size not verified): 215
- Expired alerts: 602 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 740 markets, would have won 507, +689.72 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 312 markets, would have won 250, +848.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 766/817 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6460 · valid comparisons: 5871
- Missing/untrusted: 124 sampling gaps (>6s hole or <20 samples), 427 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.69, typical gap $7.11, worst $359.05
- Coinbase would have named the wrong winner: 127/5871 (2.2%)
- Rounds settling within $10 of the target: 660, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1621, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2869, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 816 (goal: 300)
- Simulated paper trades: 215 · no-trade (expired/unconfirmed): 601
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/215 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -198.22 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 833
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 408/816 | 408 | 0 | +577.16 |
| 10s | 368/816 | 448 | 0 | +469.23 |
| 20s | 309/816 | 507 | 0 | +163.90 |
| 30s | 215/816 | 601 | 0 | -198.22 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 588 · loops: 970042 · loops over 5s: 59 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
