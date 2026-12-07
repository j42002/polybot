# polybot report

Updated 2026-12-07 01:57 UTC | 15529 checkpoints logged | 14938 graded | 3160 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3112 settled rounds observed · 478 alerts (471 delivered) · **123 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 84/2977 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 251
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1589 on 3112 rounds -> model sharper
3. **Simulated profit after fees:** -174.30 on 123 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 123 trades at the live 0.11 coefficient -184.81 · zero fee -107.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 214/471 · 10s 201/471 · 20s 171/471 · 30s 123/471
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 294 runs, stalls over 5s 23/485027 loops, longest BTC price gap 21.8s · checks with no market quote 476/15257 (book fallback used 5965) · bad close samples 62 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 123/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 123/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 281/470 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 123 tickets at every delay (right 51/123): 5s -190.29 · 10s -195.49 · 20s -180.24 · 30s -174.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 91, of which right 62/91. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2852 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2815 | 66.8% | 65.3% | +0.014 | -0.002 to +0.031 | $+407.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 2818 | 68.0% | 67.5% | +0.005 | -0.012 to +0.022 | $+144.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1459 | 45.6% | 39.0% | +0.066 | +0.043 to +0.089 | $+964.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 610 | 62.6% | 50.7% | +0.119 | +0.081 to +0.157 | $+726.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2106 -> **model is sharper**

## 3:30 left (3015 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2968 | 65.9% | 64.3% | +0.016 | +0.000 to +0.031 | $+463.87 | PASSES |
| Lean (bet the side BTC is on now) | 2974 | 72.6% | 71.7% | +0.009 | -0.006 to +0.025 | $+273.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1739 | 38.0% | 33.5% | +0.045 | +0.025 to +0.065 | $+788.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 335 | 61.8% | 51.3% | +0.105 | +0.055 to +0.156 | $+352.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1878 -> **model is sharper**

## 3:00 left (3040 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2979 | 67.3% | 64.0% | +0.033 | +0.019 to +0.048 | $+985.56 | PASSES |
| Lean (bet the side BTC is on now) | 2983 | 75.9% | 75.3% | +0.006 | -0.009 to +0.020 | $+164.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1927 | 32.0% | 28.5% | +0.035 | +0.017 to +0.052 | $+669.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 125 | 87.2% | 72.1% | +0.151 | +0.091 to +0.211 | $+188.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1670 -> **model is sharper**

## 2:00 left (3037 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2800 | 60.6% | 59.2% | +0.014 | +0.001 to +0.028 | $+405.70 | PASSES |
| Lean (bet the side BTC is on now) | 2746 | 82.0% | 80.2% | +0.018 | +0.004 to +0.031 | $+483.11 | PASSES |
| Edge (model beats the ask by 3c+) | 2283 | 21.0% | 19.5% | +0.015 | +0.002 to +0.028 | $+342.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 80 | 88.8% | 72.6% | +0.161 | +0.091 to +0.231 | $+128.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1286 -> **market is sharper**

## 1:00 left (2994 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2187 | 49.3% | 46.1% | +0.033 | +0.020 to +0.046 | $+716.44 | PASSES |
| Lean (bet the side BTC is on now) | 1796 | 86.4% | 81.4% | +0.050 | +0.034 to +0.066 | $+898.89 | PASSES |
| Edge (model beats the ask by 3c+) | 2635 | 14.8% | 11.8% | +0.030 | +0.020 to +0.040 | $+794.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0900 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3129, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3128, bias $-4.83, sd $38.54 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3650 | 1847 | 55% | 57% |
| 60%-70% | 3275 | 1980 | 65% | 71% |
| 70%-80% | 2694 | 1787 | 75% | 82% |
| 80%-90% | 5308 | 2359 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3112 | 14758 | 0.1552 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3160 (3112 with decision logging, v16+)
- Markets with a signal: 1043
- Alerts attempted: 478 · delivered: 471 · delivery failed: 7
- Simulated fills (quote available, size not verified): 123
- Expired alerts: 348 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 408 markets, would have won 274, +320.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 210 markets, would have won 166, +563.31 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 431/471 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3228 · valid comparisons: 2977
- Missing/untrusted: 62 sampling gaps (>6s hole or <20 samples), 157 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.26, typical gap $8.63, worst $359.05
- Coinbase would have named the wrong winner: 84/2977 (2.8%)
- Rounds settling within $10 of the target: 319, wrong winner 78 (24%)
- Rounds settling within $25 of the target: 798, wrong winner 84 (11%)
- Rounds settling within $50 of the target: 1391, wrong winner 84 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 470 (goal: 300)
- Simulated paper trades: 123 · no-trade (expired/unconfirmed): 347
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/123 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -174.30 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 478
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 214/470 | 256 | 0 | +154.52 |
| 10s | 201/470 | 269 | 0 | +117.73 |
| 20s | 171/470 | 299 | 0 | -17.88 |
| 30s | 123/470 | 347 | 0 | -174.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 294 · loops: 485027 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
