---
polybot_auto: true
updated: 2026-12-05 07:18 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 07:17 UTC | 13181 checkpoints logged | 12699 graded | 2689 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2641 settled rounds observed · 407 alerts (401 delivered) · **116 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2551 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 184
2. **Model vs market accuracy (Brier, lower is better):** model 0.1554 vs market 0.1583 on 2641 rounds -> model sharper
3. **Simulated profit after fees:** -165.34 on 116 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.52 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 116 trades at the live 0.11 coefficient -175.27 · zero fee -102.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 197/401 · 10s 187/401 · 20s 160/401 · 30s 116/401
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 249 runs, stalls over 5s 20/410786 loops, longest BTC price gap 21.8s · checks with no market quote 384/12909 (book fallback used 5189) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 116/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 116/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 239/401 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 116 tickets at every delay (right 48/116): 5s -180.07 · 10s -182.16 · 20s -171.78 · 30s -165.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 81, of which right 56/81. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2419 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2407 | 67.1% | 65.6% | +0.015 | -0.003 to +0.033 | $+360.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 2410 | 68.0% | 67.8% | +0.002 | -0.016 to +0.020 | $+43.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1251 | 45.6% | 39.1% | +0.065 | +0.040 to +0.090 | $+814.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 522 | 62.6% | 51.0% | +0.116 | +0.075 to +0.157 | $+606.44 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2103 -> **model is sharper**

## 3:30 left (2566 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2545 | 65.9% | 64.4% | +0.015 | -0.002 to +0.031 | $+369.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 2551 | 72.6% | 71.8% | +0.009 | -0.008 to +0.025 | $+220.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1498 | 37.3% | 33.2% | +0.041 | +0.019 to +0.062 | $+610.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 287 | 59.2% | 50.8% | +0.085 | +0.029 to +0.140 | $+242.65 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1878 -> **model is sharper**

## 3:00 left (2585 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2553 | 67.5% | 64.1% | +0.034 | +0.018 to +0.049 | $+860.21 | PASSES |
| Lean (bet the side BTC is on now) | 2556 | 76.0% | 75.4% | +0.007 | -0.009 to +0.022 | $+169.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1655 | 31.8% | 28.7% | +0.031 | +0.012 to +0.050 | $+516.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 115 | 86.1% | 71.9% | +0.142 | +0.077 to +0.207 | $+163.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1662 -> **model is sharper**

## 2:00 left (2583 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2397 | 61.0% | 59.7% | +0.013 | -0.002 to +0.027 | $+307.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 2351 | 81.6% | 80.5% | +0.012 | -0.003 to +0.026 | $+273.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1954 | 20.6% | 19.5% | +0.012 | -0.003 to +0.026 | $+228.11 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 68 | 88.2% | 72.6% | +0.157 | +0.079 to +0.235 | $+106.64 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1280 -> **market is sharper**

## 1:00 left (2546 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1868 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+562.82 | PASSES |
| Lean (bet the side BTC is on now) | 1533 | 86.1% | 81.5% | +0.046 | +0.029 to +0.063 | $+705.78 | PASSES |
| Edge (model beats the ask by 3c+) | 2268 | 14.4% | 11.7% | +0.028 | +0.017 to +0.038 | $+623.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2684, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2683, bias $-4.66, sd $37.24 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3034 | 1548 | 55% | 57% |
| 60%-70% | 2786 | 1683 | 65% | 71% |
| 70%-80% | 2308 | 1535 | 75% | 81% |
| 80%-90% | 4560 | 2016 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2641 | 12519 | 0.1554 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2689 (2641 with decision logging, v16+)
- Markets with a signal: 896
- Alerts attempted: 407 · delivered: 401 · delivery failed: 6
- Simulated fills (quote available, size not verified): 116
- Expired alerts: 285 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 355 markets, would have won 233, +222.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 180 markets, would have won 141, +467.07 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 365/401 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2735 · valid comparisons: 2551
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 123 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.77, typical gap $9.10, worst $359.05
- Coinbase would have named the wrong winner: 81/2551 (3.2%)
- Rounds settling within $10 of the target: 293, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 728, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1261, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 401 (goal: 300)
- Simulated paper trades: 116 · no-trade (expired/unconfirmed): 285
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/116 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -165.34 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 407
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 197/401 | 204 | 0 | +134.43 |
| 10s | 187/401 | 214 | 0 | +109.76 |
| 20s | 160/401 | 241 | 0 | +8.92 |
| 30s | 116/401 | 285 | 0 | -165.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 249 · loops: 410786 · loops over 5s: 20 (0.00%)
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
