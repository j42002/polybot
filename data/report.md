# polybot report

Updated 2026-12-05 05:24 UTC | 13076 checkpoints logged | 12607 graded | 2668 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2620 settled rounds observed · 404 alerts (398 delivered) · **116 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2532 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 181
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1585 on 2620 rounds -> model sharper
3. **Simulated profit after fees:** -165.34 on 116 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.52 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 116 trades at the live 0.11 coefficient -175.27 · zero fee -102.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 197/398 · 10s 187/398 · 20s 160/398 · 30s 116/398
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 247 runs, stalls over 5s 20/407486 loops, longest BTC price gap 21.8s · checks with no market quote 374/12804 (book fallback used 5165) · bad close samples 52 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 116/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 116/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 236/398 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 116 tickets at every delay (right 48/116): 5s -180.07 · 10s -182.16 · 20s -171.78 · 30s -165.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 81, of which right 56/81. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2403 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2391 | 67.0% | 65.5% | +0.015 | -0.004 to +0.033 | $+349.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 2394 | 67.9% | 67.8% | +0.001 | -0.017 to +0.019 | $+21.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1243 | 45.6% | 39.2% | +0.065 | +0.040 to +0.089 | $+803.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 519 | 62.4% | 51.0% | +0.114 | +0.073 to +0.155 | $+590.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2105 -> **model is sharper**

## 3:30 left (2547 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2526 | 65.7% | 64.4% | +0.013 | -0.004 to +0.029 | $+318.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 2532 | 72.6% | 71.8% | +0.008 | -0.009 to +0.025 | $+197.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1486 | 37.2% | 33.2% | +0.040 | +0.019 to +0.062 | $+596.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 283 | 59.0% | 50.8% | +0.082 | +0.026 to +0.138 | $+232.66 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1878 -> **model is sharper**

## 3:00 left (2566 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2534 | 67.4% | 64.1% | +0.033 | +0.018 to +0.049 | $+843.00 | PASSES |
| Lean (bet the side BTC is on now) | 2537 | 76.0% | 75.4% | +0.006 | -0.010 to +0.022 | $+156.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1646 | 31.9% | 28.7% | +0.032 | +0.013 to +0.051 | $+526.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 115 | 86.1% | 71.9% | +0.142 | +0.077 to +0.207 | $+163.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1664 -> **model is sharper**

## 2:00 left (2565 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2380 | 60.8% | 59.6% | +0.013 | -0.002 to +0.027 | $+304.72 | NO EDGE |
| Lean (bet the side BTC is on now) | 2334 | 81.7% | 80.5% | +0.012 | -0.003 to +0.027 | $+275.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1944 | 20.7% | 19.5% | +0.012 | -0.003 to +0.026 | $+231.24 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 68 | 88.2% | 72.6% | +0.157 | +0.079 to +0.235 | $+106.64 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1280 -> **market is sharper**

## 1:00 left (2526 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1853 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+552.95 | PASSES |
| Lean (bet the side BTC is on now) | 1520 | 86.0% | 81.5% | +0.045 | +0.028 to +0.062 | $+681.56 | PASSES |
| Edge (model beats the ask by 3c+) | 2252 | 14.4% | 11.6% | +0.028 | +0.017 to +0.038 | $+619.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2663, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2662, bias $-4.67, sd $37.19 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3005 | 1535 | 55% | 57% |
| 60%-70% | 2764 | 1668 | 65% | 70% |
| 70%-80% | 2293 | 1523 | 75% | 81% |
| 80%-90% | 4534 | 2002 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2620 | 12427 | 0.1556 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2668 (2620 with decision logging, v16+)
- Markets with a signal: 889
- Alerts attempted: 404 · delivered: 398 · delivery failed: 6
- Simulated fills (quote available, size not verified): 116
- Expired alerts: 282 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 351 markets, would have won 230, +213.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 180 markets, would have won 141, +467.07 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 362/398 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2713 · valid comparisons: 2532
- Missing/untrusted: 52 sampling gaps (>6s hole or <20 samples), 121 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.79, typical gap $9.12, worst $359.05
- Coinbase would have named the wrong winner: 81/2532 (3.2%)
- Rounds settling within $10 of the target: 293, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 726, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1257, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 398 (goal: 300)
- Simulated paper trades: 116 · no-trade (expired/unconfirmed): 282
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/116 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -165.34 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 404
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 197/398 | 201 | 0 | +134.43 |
| 10s | 187/398 | 211 | 0 | +109.76 |
| 20s | 160/398 | 238 | 0 | +8.92 |
| 30s | 116/398 | 282 | 0 | -165.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 247 · loops: 407486 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
