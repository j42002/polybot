---
polybot_auto: true
updated: 2026-12-07 23:16 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-07 22:49 UTC | 16678 checkpoints logged | 16071 graded | 3398 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3350 settled rounds observed · 508 alerts (501 delivered) · **129 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3201 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 269
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1583 on 3350 rounds -> model sharper
3. **Simulated profit after fees:** -166.82 on 129 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.28 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 129 trades at the live 0.11 coefficient -177.86 · zero fee -97.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 227/501 · 10s 213/501 · 20s 179/501 · 30s 129/501
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 316 runs, stalls over 5s 24/521326 loops, longest BTC price gap 21.8s · checks with no market quote 495/16406 (book fallback used 6287) · bad close samples 68 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 129/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 129/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 302/500 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 129 tickets at every delay (right 54/129): 5s -185.98 · 10s -191.18 · 20s -175.88 · 30s -166.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 98, of which right 69/98. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3072 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3035 | 66.7% | 65.4% | +0.013 | -0.004 to +0.029 | $+384.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 3038 | 67.8% | 67.6% | +0.002 | -0.015 to +0.018 | $+48.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1568 | 45.4% | 38.5% | +0.069 | +0.047 to +0.091 | $+1076.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 639 | 63.1% | 50.6% | +0.125 | +0.088 to +0.162 | $+797.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2108 -> **model is sharper**

## 3:30 left (3246 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3198 | 66.4% | 64.5% | +0.019 | +0.004 to +0.034 | $+616.14 | PASSES |
| Lean (bet the side BTC is on now) | 3204 | 72.8% | 71.8% | +0.010 | -0.005 to +0.025 | $+311.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1874 | 37.6% | 33.0% | +0.045 | +0.026 to +0.064 | $+846.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 359 | 62.7% | 51.4% | +0.113 | +0.064 to +0.161 | $+404.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1866 -> **model is sharper**

## 3:00 left (3270 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3206 | 67.2% | 64.2% | +0.031 | +0.017 to +0.045 | $+981.23 | PASSES |
| Lean (bet the side BTC is on now) | 3210 | 75.9% | 75.5% | +0.004 | -0.011 to +0.018 | $+113.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2089 | 31.5% | 28.1% | +0.034 | +0.018 to +0.051 | $+715.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 132 | 87.1% | 72.2% | +0.149 | +0.091 to +0.208 | $+197.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1661 -> **model is sharper**

## 2:00 left (3265 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3009 | 60.7% | 59.2% | +0.015 | +0.002 to +0.027 | $+440.07 | PASSES |
| Lean (bet the side BTC is on now) | 2948 | 81.9% | 80.3% | +0.016 | +0.003 to +0.029 | $+469.86 | PASSES |
| Edge (model beats the ask by 3c+) | 2470 | 20.7% | 19.3% | +0.015 | +0.002 to +0.027 | $+359.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1277 -> **market is sharper**

## 1:00 left (3218 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2354 | 49.2% | 45.9% | +0.033 | +0.021 to +0.045 | $+776.56 | PASSES |
| Lean (bet the side BTC is on now) | 1923 | 86.3% | 81.4% | +0.049 | +0.034 to +0.064 | $+941.40 | PASSES |
| Edge (model beats the ask by 3c+) | 2839 | 14.8% | 11.7% | +0.031 | +0.021 to +0.040 | $+870.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0820 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3367, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3366, bias $-4.54, sd $38.02 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3919 | 1987 | 55% | 56% |
| 60%-70% | 3524 | 2134 | 65% | 71% |
| 70%-80% | 2895 | 1928 | 75% | 82% |
| 80%-90% | 5722 | 2537 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3350 | 15891 | 0.1545 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3398 (3350 with decision logging, v16+)
- Markets with a signal: 1101
- Alerts attempted: 508 · delivered: 501 · delivery failed: 7
- Simulated fills (quote available, size not verified): 129
- Expired alerts: 372 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 435 markets, would have won 295, +378.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 461/501 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3470 · valid comparisons: 3201
- Missing/untrusted: 68 sampling gaps (>6s hole or <20 samples), 169 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.08, typical gap $8.42, worst $359.05
- Coinbase would have named the wrong winner: 89/3201 (2.8%)
- Rounds settling within $10 of the target: 335, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 838, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1472, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 500 (goal: 300)
- Simulated paper trades: 129 · no-trade (expired/unconfirmed): 371
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/129 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -166.82 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 508
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 227/500 | 273 | 0 | +246.44 |
| 10s | 213/500 | 287 | 0 | +200.51 |
| 20s | 179/500 | 321 | 0 | +12.98 |
| 30s | 129/500 | 371 | 0 | -166.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 316 · loops: 521326 · loops over 5s: 24 (0.00%)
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
