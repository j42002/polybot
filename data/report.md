# polybot report

Updated 2026-12-05 21:30 UTC | 13964 checkpoints logged | 13449 graded | 2847 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2799 settled rounds observed · 436 alerts (429 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2703 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 196
2. **Model vs market accuracy (Brier, lower is better):** model 0.1558 vs market 0.1588 on 2799 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 203/429 · 10s 191/429 · 20s 164/429 · 30s 120/429
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 264 runs, stalls over 5s 21/435530 loops, longest BTC price gap 21.8s · checks with no market quote 418/13692 (book fallback used 5469) · bad close samples 56 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 256/429 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2565 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2553 | 66.8% | 65.3% | +0.015 | -0.003 to +0.033 | $+381.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 2556 | 67.9% | 67.6% | +0.004 | -0.014 to +0.021 | $+94.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1329 | 45.7% | 39.1% | +0.067 | +0.043 to +0.091 | $+886.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 558 | 62.5% | 50.8% | +0.118 | +0.078 to +0.157 | $+656.54 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2106 -> **model is sharper**

## 3:30 left (2716 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2695 | 65.6% | 64.2% | +0.014 | -0.002 to +0.030 | $+372.63 | NO EDGE |
| Lean (bet the side BTC is on now) | 2701 | 72.5% | 71.6% | +0.009 | -0.008 to +0.025 | $+233.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1587 | 37.6% | 33.4% | +0.041 | +0.020 to +0.062 | $+655.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 308 | 60.4% | 51.0% | +0.094 | +0.040 to +0.147 | $+288.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1852 vs market 0.1882 -> **model is sharper**

## 3:00 left (2738 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2705 | 67.3% | 63.9% | +0.035 | +0.019 to +0.050 | $+934.76 | PASSES |
| Lean (bet the side BTC is on now) | 2708 | 75.9% | 75.2% | +0.007 | -0.008 to +0.023 | $+198.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1753 | 32.3% | 28.8% | +0.035 | +0.016 to +0.053 | $+609.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 86.8% | 72.0% | +0.147 | +0.086 to +0.209 | $+178.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1675 -> **model is sharper**

## 2:00 left (2734 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2538 | 61.1% | 59.6% | +0.015 | +0.001 to +0.029 | $+378.49 | PASSES |
| Lean (bet the side BTC is on now) | 2491 | 81.7% | 80.3% | +0.015 | +0.001 to +0.029 | $+368.50 | PASSES |
| Edge (model beats the ask by 3c+) | 2072 | 20.9% | 19.7% | +0.012 | -0.002 to +0.026 | $+254.40 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1292 vs market 0.1279 -> **market is sharper**

## 1:00 left (2696 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1982 | 49.2% | 46.2% | +0.031 | +0.017 to +0.044 | $+605.53 | PASSES |
| Lean (bet the side BTC is on now) | 1633 | 86.1% | 81.5% | +0.046 | +0.029 to +0.062 | $+745.78 | PASSES |
| Edge (model beats the ask by 3c+) | 2397 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+671.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2842, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2841, bias $-5.04, sd $39.28 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3265 | 1661 | 55% | 57% |
| 60%-70% | 2969 | 1792 | 65% | 71% |
| 70%-80% | 2431 | 1616 | 75% | 81% |
| 80%-90% | 4773 | 2121 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2799 | 13269 | 0.1558 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2847 (2799 with decision logging, v16+)
- Markets with a signal: 960
- Alerts attempted: 436 · delivered: 429 · delivery failed: 7
- Simulated fills (quote available, size not verified): 120
- Expired alerts: 309 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 380 markets, would have won 254, +276.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 195 markets, would have won 152, +502.79 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 391/429 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2899 · valid comparisons: 2703
- Missing/untrusted: 56 sampling gaps (>6s hole or <20 samples), 132 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.56, typical gap $8.95, worst $359.05
- Coinbase would have named the wrong winner: 82/2703 (3.0%)
- Rounds settling within $10 of the target: 301, wrong winner 76 (25%)
- Rounds settling within $25 of the target: 744, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1302, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 429 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 309
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 436
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 203/429 | 226 | 0 | +117.99 |
| 10s | 191/429 | 238 | 0 | +86.25 |
| 20s | 164/429 | 265 | 0 | -14.59 |
| 30s | 120/429 | 309 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 264 · loops: 435530 · loops over 5s: 21 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
