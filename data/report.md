# polybot report

Updated 2026-12-07 19:58 UTC | 16520 checkpoints logged | 15920 graded | 3365 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3317 settled rounds observed · 506 alerts (499 delivered) · **129 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3170 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 267
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1582 on 3317 rounds -> model sharper
3. **Simulated profit after fees:** -166.82 on 129 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.28 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 129 trades at the live 0.11 coefficient -177.86 · zero fee -97.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 226/499 · 10s 213/499 · 20s 179/499 · 30s 129/499
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 313 runs, stalls over 5s 24/516376 loops, longest BTC price gap 21.8s · checks with no market quote 488/16248 (book fallback used 6214) · bad close samples 67 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 129/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 129/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 300/498 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 129 tickets at every delay (right 54/129): 5s -185.98 · 10s -191.18 · 20s -175.88 · 30s -166.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 97, of which right 68/97. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3045 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3008 | 66.7% | 65.4% | +0.013 | -0.004 to +0.029 | $+385.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 3011 | 67.9% | 67.6% | +0.002 | -0.014 to +0.018 | $+61.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1560 | 45.3% | 38.5% | +0.067 | +0.045 to +0.090 | $+1050.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 637 | 63.1% | 50.6% | +0.125 | +0.088 to +0.162 | $+796.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2105 -> **model is sharper**

## 3:30 left (3215 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3167 | 66.3% | 64.5% | +0.018 | +0.003 to +0.033 | $+572.22 | PASSES |
| Lean (bet the side BTC is on now) | 3173 | 72.8% | 71.8% | +0.010 | -0.005 to +0.025 | $+310.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1858 | 37.6% | 33.1% | +0.045 | +0.026 to +0.064 | $+839.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 357 | 62.5% | 51.4% | +0.111 | +0.062 to +0.160 | $+395.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1867 -> **model is sharper**

## 3:00 left (3239 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3175 | 67.2% | 64.1% | +0.031 | +0.017 to +0.045 | $+996.71 | PASSES |
| Lean (bet the side BTC is on now) | 3179 | 75.8% | 75.5% | +0.004 | -0.011 to +0.018 | $+113.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2063 | 31.7% | 28.2% | +0.034 | +0.017 to +0.051 | $+707.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 132 | 87.1% | 72.2% | +0.149 | +0.091 to +0.208 | $+197.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1663 -> **model is sharper**

## 2:00 left (3234 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2981 | 60.8% | 59.3% | +0.015 | +0.002 to +0.028 | $+446.45 | PASSES |
| Lean (bet the side BTC is on now) | 2920 | 82.0% | 80.3% | +0.017 | +0.004 to +0.030 | $+495.26 | PASSES |
| Edge (model beats the ask by 3c+) | 2443 | 20.8% | 19.3% | +0.014 | +0.002 to +0.027 | $+352.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1275 -> **market is sharper**

## 1:00 left (3187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2332 | 49.1% | 45.9% | +0.032 | +0.020 to +0.044 | $+747.05 | PASSES |
| Lean (bet the side BTC is on now) | 1906 | 86.4% | 81.5% | +0.049 | +0.034 to +0.065 | $+943.30 | PASSES |
| Edge (model beats the ask by 3c+) | 2812 | 14.7% | 11.7% | +0.030 | +0.021 to +0.040 | $+849.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0820 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3334, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3333, bias $-4.57, sd $38.16 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3888 | 1968 | 55% | 57% |
| 60%-70% | 3483 | 2110 | 65% | 71% |
| 70%-80% | 2870 | 1909 | 75% | 82% |
| 80%-90% | 5668 | 2515 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3317 | 15740 | 0.1545 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3365 (3317 with decision logging, v16+)
- Markets with a signal: 1097
- Alerts attempted: 506 · delivered: 499 · delivery failed: 7
- Simulated fills (quote available, size not verified): 129
- Expired alerts: 370 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 434 markets, would have won 295, +382.71 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 214 markets, would have won 170, +578.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 459/499 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3437 · valid comparisons: 3170
- Missing/untrusted: 67 sampling gaps (>6s hole or <20 samples), 168 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.12, typical gap $8.45, worst $359.05
- Coinbase would have named the wrong winner: 89/3170 (2.8%)
- Rounds settling within $10 of the target: 332, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 827, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1457, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 498 (goal: 300)
- Simulated paper trades: 129 · no-trade (expired/unconfirmed): 369
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/129 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -166.82 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 506
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 226/498 | 272 | 0 | +237.30 |
| 10s | 213/498 | 285 | 0 | +200.51 |
| 20s | 179/498 | 319 | 0 | +12.98 |
| 30s | 129/498 | 369 | 0 | -166.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 313 · loops: 516376 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
