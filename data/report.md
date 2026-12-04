# polybot report

Updated 2026-12-04 20:52 UTC | 12654 checkpoints logged | 12196 graded | 2581 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2533 settled rounds observed · 387 alerts (381 delivered) · **114 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2449 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 165
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1591 on 2533 rounds -> model sharper
3. **Simulated profit after fees:** -144.21 on 114 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.38 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 114 trades at the live 0.11 coefficient -153.96 · zero fee -82.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 192/381 · 10s 182/381 · 20s 158/381 · 30s 114/381
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 238 runs, stalls over 5s 20/392636 loops, longest BTC price gap 21.8s · checks with no market quote 361/12382 (book fallback used 5044) · bad close samples 51 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 114/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 114/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 224/381 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 114 tickets at every delay (right 48/114): 5s -158.95 · 10s -161.04 · 20s -150.66 · 30s -144.21. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 78, of which right 53/78. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2325 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2313 | 66.8% | 65.7% | +0.011 | -0.008 to +0.030 | $+253.68 | NO EDGE |
| Lean (bet the side BTC is on now) | 2316 | 67.7% | 67.9% | -0.002 | -0.021 to +0.016 | $-55.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1207 | 45.3% | 39.1% | +0.062 | +0.037 to +0.087 | $+745.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 504 | 61.9% | 51.1% | +0.108 | +0.066 to +0.150 | $+545.80 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2105 -> **model is sharper**

## 3:30 left (2463 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2442 | 65.6% | 64.4% | +0.012 | -0.005 to +0.029 | $+288.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 2448 | 72.5% | 71.9% | +0.006 | -0.011 to +0.023 | $+142.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1438 | 37.6% | 33.3% | +0.044 | +0.022 to +0.066 | $+628.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 271 | 59.4% | 50.8% | +0.086 | +0.028 to +0.143 | $+232.19 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1888 -> **model is sharper**

## 3:00 left (2482 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2450 | 67.4% | 64.0% | +0.034 | +0.018 to +0.050 | $+839.98 | PASSES |
| Lean (bet the side BTC is on now) | 2453 | 76.0% | 75.4% | +0.006 | -0.010 to +0.022 | $+151.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1593 | 32.1% | 28.8% | +0.033 | +0.014 to +0.052 | $+527.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 112 | 86.6% | 71.9% | +0.148 | +0.083 to +0.212 | $+165.28 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1669 -> **model is sharper**

## 2:00 left (2482 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2299 | 60.9% | 59.5% | +0.014 | -0.001 to +0.028 | $+313.50 | NO EDGE |
| Lean (bet the side BTC is on now) | 2254 | 81.7% | 80.5% | +0.012 | -0.003 to +0.027 | $+266.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1875 | 20.9% | 19.5% | +0.014 | -0.001 to +0.028 | $+253.85 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 67 | 88.1% | 72.6% | +0.154 | +0.075 to +0.234 | $+103.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1285 -> **market is sharper**

## 1:00 left (2444 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1792 | 49.0% | 46.0% | +0.030 | +0.016 to +0.044 | $+538.00 | PASSES |
| Lean (bet the side BTC is on now) | 1471 | 85.7% | 81.5% | +0.043 | +0.025 to +0.060 | $+627.86 | PASSES |
| Edge (model beats the ask by 3c+) | 2175 | 14.3% | 11.5% | +0.028 | +0.017 to +0.039 | $+609.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0853 vs market 0.0903 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2576, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2575, bias $-4.73, sd $31.34 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2892 | 1480 | 55% | 57% |
| 60%-70% | 2676 | 1609 | 65% | 70% |
| 70%-80% | 2212 | 1472 | 75% | 81% |
| 80%-90% | 4405 | 1941 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2533 | 12016 | 0.1561 | 0.1591 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2581 (2533 with decision logging, v16+)
- Markets with a signal: 860
- Alerts attempted: 387 · delivered: 381 · delivery failed: 6
- Simulated fills (quote available, size not verified): 114
- Expired alerts: 267 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 342 markets, would have won 226, +222.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 176 markets, would have won 137, +446.68 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 346/381 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2614 · valid comparisons: 2449
- Missing/untrusted: 51 sampling gaps (>6s hole or <20 samples), 106 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.67, typical gap $5.78, worst $109.38
- Coinbase would have named the wrong winner: 81/2449 (3.3%)
- Rounds settling within $10 of the target: 291, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 723, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1248, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 381 (goal: 300)
- Simulated paper trades: 114 · no-trade (expired/unconfirmed): 267
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/114 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -144.21 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 387
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 192/381 | 189 | 0 | +128.81 |
| 10s | 182/381 | 199 | 0 | +104.14 |
| 20s | 158/381 | 223 | 0 | +30.04 |
| 30s | 114/381 | 267 | 0 | -144.21 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 238 · loops: 392636 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
