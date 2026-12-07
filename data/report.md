# polybot report

Updated 2026-12-07 18:05 UTC | 16417 checkpoints logged | 15820 graded | 3344 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3296 settled rounds observed · 503 alerts (496 delivered) · **129 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3150 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 265
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1583 on 3296 rounds -> model sharper
3. **Simulated profit after fees:** -166.82 on 129 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.28 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 129 trades at the live 0.11 coefficient -177.86 · zero fee -97.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 225/496 · 10s 212/496 · 20s 178/496 · 30s 129/496
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 311 runs, stalls over 5s 24/513076 loops, longest BTC price gap 21.8s · checks with no market quote 484/16145 (book fallback used 6175) · bad close samples 67 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 129/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 129/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 297/495 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 129 tickets at every delay (right 54/129): 5s -185.98 · 10s -191.18 · 20s -175.88 · 30s -166.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 96, of which right 67/96. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3028 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2991 | 66.7% | 65.4% | +0.013 | -0.003 to +0.030 | $+393.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 2994 | 67.8% | 67.7% | +0.002 | -0.015 to +0.018 | $+53.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1555 | 45.3% | 38.5% | +0.067 | +0.045 to +0.089 | $+1046.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 636 | 63.1% | 50.6% | +0.125 | +0.087 to +0.162 | $+791.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2105 -> **model is sharper**

## 3:30 left (3194 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3146 | 66.2% | 64.5% | +0.017 | +0.002 to +0.032 | $+542.59 | PASSES |
| Lean (bet the side BTC is on now) | 3152 | 72.7% | 71.8% | +0.008 | -0.007 to +0.024 | $+266.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1848 | 37.6% | 33.1% | +0.045 | +0.025 to +0.064 | $+823.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 353 | 62.3% | 51.4% | +0.109 | +0.060 to +0.158 | $+386.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1868 -> **model is sharper**

## 3:00 left (3218 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3154 | 67.2% | 64.0% | +0.032 | +0.018 to +0.046 | $+1001.05 | PASSES |
| Lean (bet the side BTC is on now) | 3158 | 75.8% | 75.5% | +0.004 | -0.011 to +0.018 | $+111.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2048 | 31.6% | 28.2% | +0.034 | +0.017 to +0.051 | $+703.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 130 | 86.9% | 72.1% | +0.148 | +0.089 to +0.207 | $+192.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1665 -> **model is sharper**

## 2:00 left (3213 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2961 | 60.8% | 59.3% | +0.015 | +0.002 to +0.028 | $+438.69 | PASSES |
| Lean (bet the side BTC is on now) | 2900 | 82.0% | 80.3% | +0.017 | +0.004 to +0.030 | $+494.97 | PASSES |
| Edge (model beats the ask by 3c+) | 2425 | 20.7% | 19.3% | +0.014 | +0.001 to +0.027 | $+351.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 82 | 89.0% | 72.7% | +0.164 | +0.095 to +0.232 | $+134.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1276 -> **market is sharper**

## 1:00 left (3167 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2319 | 49.1% | 45.9% | +0.032 | +0.019 to +0.044 | $+732.14 | PASSES |
| Lean (bet the side BTC is on now) | 1896 | 86.4% | 81.5% | +0.049 | +0.034 to +0.064 | $+934.53 | PASSES |
| Edge (model beats the ask by 3c+) | 2792 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+837.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0822 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3313, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3312, bias $-4.57, sd $38.25 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3859 | 1955 | 55% | 56% |
| 60%-70% | 3460 | 2095 | 65% | 71% |
| 70%-80% | 2856 | 1899 | 75% | 82% |
| 80%-90% | 5634 | 2499 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3296 | 15640 | 0.1546 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3344 (3296 with decision logging, v16+)
- Markets with a signal: 1089
- Alerts attempted: 503 · delivered: 496 · delivery failed: 7
- Simulated fills (quote available, size not verified): 129
- Expired alerts: 367 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 428 markets, would have won 290, +371.14 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 214 markets, would have won 170, +578.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 456/496 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3415 · valid comparisons: 3150
- Missing/untrusted: 67 sampling gaps (>6s hole or <20 samples), 166 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.14, typical gap $8.47, worst $359.05
- Coinbase would have named the wrong winner: 89/3150 (2.8%)
- Rounds settling within $10 of the target: 329, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 824, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1451, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 495 (goal: 300)
- Simulated paper trades: 129 · no-trade (expired/unconfirmed): 366
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/129 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -166.82 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 503
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 225/495 | 270 | 0 | +226.53 |
| 10s | 212/495 | 283 | 0 | +189.74 |
| 20s | 178/495 | 317 | 0 | +2.21 |
| 30s | 129/495 | 366 | 0 | -166.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 311 · loops: 513076 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
