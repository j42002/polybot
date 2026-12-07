---
polybot_auto: true
updated: 2026-12-07 22:19 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-07 21:52 UTC | 16625 checkpoints logged | 16017 graded | 3386 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3338 settled rounds observed · 507 alerts (500 delivered) · **129 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3189 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 270
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1581 on 3338 rounds -> model sharper
3. **Simulated profit after fees:** -166.82 on 129 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.28 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 129 trades at the live 0.11 coefficient -177.86 · zero fee -97.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 227/500 · 10s 213/500 · 20s 179/500 · 30s 129/500
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 315 runs, stalls over 5s 24/519676 loops, longest BTC price gap 21.8s · checks with no market quote 493/16353 (book fallback used 6264) · bad close samples 68 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 129/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 129/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 301/499 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 129 tickets at every delay (right 54/129): 5s -185.98 · 10s -191.18 · 20s -175.88 · 30s -166.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 98, of which right 69/98. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3062 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3025 | 66.7% | 65.4% | +0.013 | -0.003 to +0.029 | $+390.57 | NO EDGE |
| Lean (bet the side BTC is on now) | 3028 | 67.8% | 67.7% | +0.002 | -0.014 to +0.018 | $+55.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1565 | 45.3% | 38.5% | +0.068 | +0.046 to +0.090 | $+1061.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 639 | 63.1% | 50.6% | +0.125 | +0.088 to +0.162 | $+797.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2107 -> **model is sharper**

## 3:30 left (3235 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3187 | 66.4% | 64.5% | +0.019 | +0.004 to +0.034 | $+602.57 | PASSES |
| Lean (bet the side BTC is on now) | 3193 | 72.8% | 71.8% | +0.010 | -0.005 to +0.025 | $+321.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1867 | 37.5% | 33.1% | +0.045 | +0.026 to +0.064 | $+837.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 358 | 62.6% | 51.4% | +0.112 | +0.063 to +0.160 | $+400.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1866 -> **model is sharper**

## 3:00 left (3259 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3195 | 67.2% | 64.1% | +0.031 | +0.017 to +0.045 | $+984.28 | PASSES |
| Lean (bet the side BTC is on now) | 3199 | 75.8% | 75.5% | +0.003 | -0.011 to +0.018 | $+108.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2080 | 31.6% | 28.1% | +0.035 | +0.018 to +0.051 | $+720.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 132 | 87.1% | 72.2% | +0.149 | +0.091 to +0.208 | $+197.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1662 -> **model is sharper**

## 2:00 left (3254 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2999 | 60.8% | 59.3% | +0.015 | +0.002 to +0.028 | $+445.87 | PASSES |
| Lean (bet the side BTC is on now) | 2938 | 82.0% | 80.3% | +0.016 | +0.003 to +0.029 | $+475.63 | PASSES |
| Edge (model beats the ask by 3c+) | 2461 | 20.7% | 19.3% | +0.014 | +0.001 to +0.027 | $+346.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1274 -> **market is sharper**

## 1:00 left (3207 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2347 | 49.1% | 45.9% | +0.032 | +0.020 to +0.045 | $+757.29 | PASSES |
| Lean (bet the side BTC is on now) | 1917 | 86.4% | 81.4% | +0.050 | +0.035 to +0.065 | $+954.60 | PASSES |
| Edge (model beats the ask by 3c+) | 2828 | 14.7% | 11.7% | +0.030 | +0.021 to +0.040 | $+854.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0819 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3355, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3354, bias $-4.56, sd $38.07 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3907 | 1980 | 55% | 56% |
| 60%-70% | 3505 | 2125 | 65% | 71% |
| 70%-80% | 2889 | 1923 | 75% | 82% |
| 80%-90% | 5705 | 2531 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3338 | 15837 | 0.1545 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3386 (3338 with decision logging, v16+)
- Markets with a signal: 1100
- Alerts attempted: 507 · delivered: 500 · delivery failed: 7
- Simulated fills (quote available, size not verified): 129
- Expired alerts: 371 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 435 markets, would have won 295, +378.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 460/500 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3459 · valid comparisons: 3189
- Missing/untrusted: 68 sampling gaps (>6s hole or <20 samples), 170 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.10, typical gap $8.43, worst $359.05
- Coinbase would have named the wrong winner: 89/3189 (2.8%)
- Rounds settling within $10 of the target: 333, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 833, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1466, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 499 (goal: 300)
- Simulated paper trades: 129 · no-trade (expired/unconfirmed): 370
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/129 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -166.82 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 507
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 227/499 | 272 | 0 | +246.44 |
| 10s | 213/499 | 286 | 0 | +200.51 |
| 20s | 179/499 | 320 | 0 | +12.98 |
| 30s | 129/499 | 370 | 0 | -166.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 315 · loops: 519676 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
