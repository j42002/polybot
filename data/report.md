# polybot report

Updated 2026-12-04 22:46 UTC | 12760 checkpoints logged | 12301 graded | 2603 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2555 settled rounds observed · 390 alerts (384 delivered) · **114 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2470 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 166
2. **Model vs market accuracy (Brier, lower is better):** model 0.1563 vs market 0.1594 on 2555 rounds -> model sharper
3. **Simulated profit after fees:** -144.21 on 114 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.38 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 114 trades at the live 0.11 coefficient -153.96 · zero fee -82.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 193/384 · 10s 183/384 · 20s 158/384 · 30s 114/384
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 240 runs, stalls over 5s 20/395936 loops, longest BTC price gap 21.8s · checks with no market quote 362/12488 (book fallback used 5077) · bad close samples 52 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 114/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 114/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 226/384 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 114 tickets at every delay (right 48/114): 5s -158.95 · 10s -161.04 · 20s -150.66 · 30s -144.21. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 79, of which right 54/79. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2333 | 66.7% | 65.6% | +0.010 | -0.008 to +0.029 | $+243.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 2336 | 67.6% | 67.9% | -0.003 | -0.022 to +0.016 | $-68.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1218 | 45.3% | 39.1% | +0.062 | +0.037 to +0.087 | $+755.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 508 | 61.8% | 51.1% | +0.107 | +0.065 to +0.149 | $+544.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2110 -> **model is sharper**

## 3:30 left (2484 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2463 | 65.5% | 64.4% | +0.011 | -0.007 to +0.028 | $+261.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 2469 | 72.4% | 71.9% | +0.005 | -0.012 to +0.023 | $+134.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1450 | 37.6% | 33.3% | +0.043 | +0.021 to +0.065 | $+626.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 272 | 59.2% | 50.9% | +0.083 | +0.026 to +0.141 | $+226.26 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1854 vs market 0.1891 -> **model is sharper**

## 3:00 left (2504 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2472 | 67.4% | 64.0% | +0.034 | +0.018 to +0.050 | $+849.03 | PASSES |
| Lean (bet the side BTC is on now) | 2475 | 75.8% | 75.4% | +0.004 | -0.012 to +0.020 | $+108.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1608 | 32.1% | 28.7% | +0.034 | +0.014 to +0.053 | $+542.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 113 | 85.8% | 71.8% | +0.140 | +0.075 to +0.206 | $+158.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1674 -> **model is sharper**

## 2:00 left (2503 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2319 | 60.9% | 59.5% | +0.014 | -0.001 to +0.029 | $+325.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 2274 | 81.5% | 80.4% | +0.011 | -0.004 to +0.026 | $+253.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1893 | 20.9% | 19.5% | +0.013 | -0.001 to +0.028 | $+252.78 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 67 | 88.1% | 72.6% | +0.154 | +0.075 to +0.234 | $+103.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1292 -> **market is sharper**

## 1:00 left (2465 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1811 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+547.97 | PASSES |
| Lean (bet the side BTC is on now) | 1487 | 85.9% | 81.5% | +0.044 | +0.026 to +0.061 | $+648.50 | PASSES |
| Edge (model beats the ask by 3c+) | 2195 | 14.3% | 11.6% | +0.027 | +0.016 to +0.038 | $+590.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0850 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2598, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2597, bias $-4.92, sd $31.73 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2918 | 1493 | 55% | 57% |
| 60%-70% | 2699 | 1626 | 65% | 70% |
| 70%-80% | 2241 | 1489 | 75% | 81% |
| 80%-90% | 4432 | 1955 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2555 | 12121 | 0.1563 | 0.1594 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2603 (2555 with decision logging, v16+)
- Markets with a signal: 866
- Alerts attempted: 390 · delivered: 384 · delivery failed: 6
- Simulated fills (quote available, size not verified): 114
- Expired alerts: 270 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 345 markets, would have won 226, +205.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 176 markets, would have won 137, +446.68 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 348/384 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2636 · valid comparisons: 2470
- Missing/untrusted: 52 sampling gaps (>6s hole or <20 samples), 106 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.70, typical gap $5.78, worst $109.38
- Coinbase would have named the wrong winner: 81/2470 (3.3%)
- Rounds settling within $10 of the target: 291, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 723, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1251, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 384 (goal: 300)
- Simulated paper trades: 114 · no-trade (expired/unconfirmed): 270
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/114 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -144.21 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 390
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 193/384 | 191 | 0 | +134.83 |
| 10s | 183/384 | 201 | 0 | +110.16 |
| 20s | 158/384 | 226 | 0 | +30.04 |
| 30s | 114/384 | 270 | 0 | -144.21 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 240 · loops: 395936 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
