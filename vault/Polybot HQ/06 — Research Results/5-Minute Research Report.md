---
polybot_auto: true
updated: 2026-12-08 02:37 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-08 02:37 UTC | 16884 checkpoints logged | 16266 graded | 3440 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3392 settled rounds observed · 515 alerts (508 delivered) · **132 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3240 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 274
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1581 on 3392 rounds -> model sharper
3. **Simulated profit after fees:** -176.12 on 132 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.30 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 132 trades at the live 0.11 coefficient -187.40 · zero fee -104.78. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 232/508 · 10s 217/508 · 20s 182/508 · 30s 132/508
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 320 runs, stalls over 5s 24/527926 loops, longest BTC price gap 21.8s · checks with no market quote 504/16612 (book fallback used 6360) · bad close samples 69 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 132/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 132/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 306/507 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 132 tickets at every delay (right 55/132): 5s -195.35 · 10s -200.48 · 20s -185.18 · 30s -176.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 100, of which right 70/100. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3109 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3072 | 66.6% | 65.4% | +0.012 | -0.004 to +0.028 | $+363.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 3075 | 67.8% | 67.6% | +0.001 | -0.015 to +0.018 | $+45.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1584 | 45.5% | 38.5% | +0.069 | +0.047 to +0.091 | $+1097.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 647 | 62.9% | 50.6% | +0.123 | +0.087 to +0.160 | $+798.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2110 -> **model is sharper**

## 3:30 left (3286 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3238 | 66.5% | 64.5% | +0.020 | +0.005 to +0.035 | $+641.62 | PASSES |
| Lean (bet the side BTC is on now) | 3244 | 73.0% | 71.8% | +0.012 | -0.003 to +0.027 | $+379.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1898 | 37.7% | 33.1% | +0.046 | +0.027 to +0.065 | $+874.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 363 | 62.8% | 51.5% | +0.113 | +0.065 to +0.162 | $+411.42 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1865 -> **model is sharper**

## 3:00 left (3309 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3245 | 67.4% | 64.2% | +0.031 | +0.018 to +0.045 | $+1020.11 | PASSES |
| Lean (bet the side BTC is on now) | 3249 | 76.0% | 75.5% | +0.005 | -0.009 to +0.019 | $+156.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2110 | 31.6% | 28.1% | +0.035 | +0.018 to +0.051 | $+729.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 87.2% | 72.2% | +0.151 | +0.093 to +0.208 | $+200.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1638 vs market 0.1659 -> **model is sharper**

## 2:00 left (3305 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3047 | 60.6% | 59.2% | +0.015 | +0.002 to +0.027 | $+446.47 | PASSES |
| Lean (bet the side BTC is on now) | 2985 | 82.0% | 80.3% | +0.017 | +0.004 to +0.030 | $+499.37 | PASSES |
| Edge (model beats the ask by 3c+) | 2498 | 20.7% | 19.2% | +0.014 | +0.001 to +0.027 | $+353.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1273 -> **market is sharper**

## 1:00 left (3257 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2384 | 49.2% | 45.8% | +0.034 | +0.021 to +0.046 | $+804.65 | PASSES |
| Lean (bet the side BTC is on now) | 1947 | 86.3% | 81.3% | +0.050 | +0.035 to +0.065 | $+974.50 | PASSES |
| Edge (model beats the ask by 3c+) | 2871 | 14.8% | 11.7% | +0.031 | +0.021 to +0.040 | $+880.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0818 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3409, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3408, bias $-4.52, sd $37.88 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3978 | 2015 | 55% | 57% |
| 60%-70% | 3559 | 2153 | 65% | 71% |
| 70%-80% | 2926 | 1952 | 75% | 82% |
| 80%-90% | 5792 | 2570 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3392 | 16086 | 0.1544 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3440 (3392 with decision logging, v16+)
- Markets with a signal: 1113
- Alerts attempted: 515 · delivered: 508 · delivery failed: 7
- Simulated fills (quote available, size not verified): 132
- Expired alerts: 376 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 441 markets, would have won 299, +385.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 467/508 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3514 · valid comparisons: 3240
- Missing/untrusted: 69 sampling gaps (>6s hole or <20 samples), 173 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.01, typical gap $8.41, worst $359.05
- Coinbase would have named the wrong winner: 90/3240 (2.8%)
- Rounds settling within $10 of the target: 338, wrong winner 84 (25%)
- Rounds settling within $25 of the target: 845, wrong winner 90 (11%)
- Rounds settling within $50 of the target: 1485, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 507 (goal: 300)
- Simulated paper trades: 132 · no-trade (expired/unconfirmed): 375
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 55/132 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -176.12 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 515
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 232/507 | 275 | 0 | +231.60 |
| 10s | 217/507 | 290 | 0 | +180.69 |
| 20s | 182/507 | 325 | 0 | +3.68 |
| 30s | 132/507 | 375 | 0 | -176.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 320 · loops: 527926 · loops over 5s: 24 (0.00%)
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
