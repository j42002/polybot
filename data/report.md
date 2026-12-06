# polybot report

Updated 2026-12-06 03:12 UTC | 14273 checkpoints logged | 13745 graded | 2908 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2860 settled rounds observed · 445 alerts (438 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2762 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 203
2. **Model vs market accuracy (Brier, lower is better):** model 0.1558 vs market 0.1589 on 2860 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 204/438 · 10s 192/438 · 20s 165/438 · 30s 120/438
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 270 runs, stalls over 5s 23/445427 loops, longest BTC price gap 21.8s · checks with no market quote 431/14001 (book fallback used 5602) · bad close samples 57 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 260/437 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 84, of which right 57/84. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2623 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2611 | 66.8% | 65.3% | +0.015 | -0.003 to +0.033 | $+392.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 2614 | 67.9% | 67.5% | +0.004 | -0.014 to +0.021 | $+100.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1351 | 45.9% | 39.2% | +0.067 | +0.043 to +0.091 | $+909.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 572 | 62.4% | 50.8% | +0.116 | +0.077 to +0.155 | $+664.44 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2109 -> **model is sharper**

## 3:30 left (2777 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2756 | 65.7% | 64.3% | +0.015 | -0.002 to +0.031 | $+403.46 | NO EDGE |
| Lean (bet the side BTC is on now) | 2762 | 72.4% | 71.6% | +0.009 | -0.008 to +0.025 | $+235.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1615 | 38.0% | 33.5% | +0.045 | +0.024 to +0.065 | $+722.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 315 | 61.0% | 51.2% | +0.098 | +0.046 to +0.150 | $+308.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1886 -> **model is sharper**

## 3:00 left (2798 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2765 | 67.4% | 63.9% | +0.035 | +0.020 to +0.050 | $+969.25 | PASSES |
| Lean (bet the side BTC is on now) | 2768 | 75.9% | 75.2% | +0.007 | -0.009 to +0.022 | $+182.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1789 | 32.3% | 28.8% | +0.034 | +0.016 to +0.052 | $+611.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1673 -> **model is sharper**

## 2:00 left (2793 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2596 | 60.8% | 59.4% | +0.015 | +0.001 to +0.028 | $+378.49 | PASSES |
| Lean (bet the side BTC is on now) | 2548 | 81.8% | 80.2% | +0.016 | +0.002 to +0.030 | $+402.17 | PASSES |
| Edge (model beats the ask by 3c+) | 2112 | 20.8% | 19.7% | +0.011 | -0.003 to +0.025 | $+231.35 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1294 vs market 0.1280 -> **market is sharper**

## 1:00 left (2754 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2024 | 49.5% | 46.3% | +0.032 | +0.019 to +0.045 | $+646.01 | PASSES |
| Lean (bet the side BTC is on now) | 1670 | 86.2% | 81.5% | +0.047 | +0.030 to +0.063 | $+778.99 | PASSES |
| Edge (model beats the ask by 3c+) | 2447 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+680.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0839 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2903, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2902, bias $-5.06, sd $39.22 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3345 | 1702 | 55% | 57% |
| 60%-70% | 3030 | 1832 | 65% | 71% |
| 70%-80% | 2489 | 1652 | 75% | 81% |
| 80%-90% | 4870 | 2167 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2860 | 13565 | 0.1558 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2908 (2860 with decision logging, v16+)
- Markets with a signal: 982
- Alerts attempted: 445 · delivered: 438 · delivery failed: 7
- Simulated fills (quote available, size not verified): 120
- Expired alerts: 318 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 391 markets, would have won 262, +299.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 198 markets, would have won 155, +512.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 400/438 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2965 · valid comparisons: 2762
- Missing/untrusted: 57 sampling gaps (>6s hole or <20 samples), 138 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.48, typical gap $8.88, worst $359.05
- Coinbase would have named the wrong winner: 83/2762 (3.0%)
- Rounds settling within $10 of the target: 303, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 753, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1318, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 437 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 317
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 445
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 204/437 | 233 | 0 | +107.45 |
| 10s | 192/437 | 245 | 0 | +75.71 |
| 20s | 165/437 | 272 | 0 | -25.13 |
| 30s | 120/437 | 317 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 270 · loops: 445427 · loops over 5s: 23 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
