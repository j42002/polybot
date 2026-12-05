# polybot report

Updated 2026-12-05 11:05 UTC | 13391 checkpoints logged | 12901 graded | 2732 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2684 settled rounds observed · 416 alerts (410 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2593 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 185
2. **Model vs market accuracy (Brier, lower is better):** model 0.1555 vs market 0.1583 on 2684 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 201/410 · 10s 190/410 · 20s 163/410 · 30s 119/410
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 253 runs, stalls over 5s 20/417386 loops, longest BTC price gap 21.8s · checks with no market quote 394/13119 (book fallback used 5257) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 244/410 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 82, of which right 56/82. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2459 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2447 | 67.1% | 65.5% | +0.016 | -0.003 to +0.034 | $+381.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2450 | 68.0% | 67.8% | +0.002 | -0.016 to +0.021 | $+61.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1272 | 45.4% | 39.1% | +0.063 | +0.039 to +0.088 | $+804.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 530 | 62.5% | 50.9% | +0.115 | +0.074 to +0.156 | $+610.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2099 -> **model is sharper**

## 3:30 left (2605 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2584 | 65.8% | 64.4% | +0.014 | -0.003 to +0.031 | $+360.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 2590 | 72.7% | 71.7% | +0.009 | -0.007 to +0.026 | $+242.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1521 | 37.4% | 33.3% | +0.041 | +0.020 to +0.062 | $+624.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 293 | 59.7% | 50.8% | +0.090 | +0.035 to +0.145 | $+262.56 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1878 -> **model is sharper**

## 3:00 left (2626 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2593 | 67.6% | 64.1% | +0.036 | +0.020 to +0.051 | $+927.80 | PASSES |
| Lean (bet the side BTC is on now) | 2596 | 76.0% | 75.3% | +0.007 | -0.009 to +0.023 | $+180.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1683 | 31.9% | 28.8% | +0.031 | +0.013 to +0.050 | $+529.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 117 | 86.3% | 72.0% | +0.144 | +0.080 to +0.207 | $+168.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1660 -> **model is sharper**

## 2:00 left (2624 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2434 | 60.7% | 59.5% | +0.012 | -0.002 to +0.027 | $+299.46 | NO EDGE |
| Lean (bet the side BTC is on now) | 2387 | 81.7% | 80.4% | +0.013 | -0.002 to +0.027 | $+299.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1984 | 20.5% | 19.4% | +0.011 | -0.004 to +0.025 | $+215.29 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 69 | 87.0% | 72.5% | +0.145 | +0.064 to +0.225 | $+99.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1292 vs market 0.1278 -> **market is sharper**

## 1:00 left (2587 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1897 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+564.10 | PASSES |
| Lean (bet the side BTC is on now) | 1560 | 86.0% | 81.5% | +0.045 | +0.028 to +0.062 | $+702.59 | PASSES |
| Edge (model beats the ask by 3c+) | 2303 | 14.5% | 11.8% | +0.028 | +0.017 to +0.038 | $+633.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2727, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2726, bias $-4.66, sd $38.82 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3096 | 1574 | 55% | 57% |
| 60%-70% | 2830 | 1710 | 65% | 71% |
| 70%-80% | 2347 | 1559 | 75% | 81% |
| 80%-90% | 4617 | 2042 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2684 | 12721 | 0.1555 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2732 (2684 with decision logging, v16+)
- Markets with a signal: 912
- Alerts attempted: 416 · delivered: 410 · delivery failed: 6
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 291 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 360 markets, would have won 237, +229.39 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 183 markets, would have won 143, +473.68 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 373/410 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2778 · valid comparisons: 2593
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 124 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.71, typical gap $9.06, worst $359.05
- Coinbase would have named the wrong winner: 81/2593 (3.1%)
- Rounds settling within $10 of the target: 295, wrong winner 75 (25%)
- Rounds settling within $25 of the target: 734, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1277, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 410 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 291
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 416
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 201/410 | 209 | 0 | +114.07 |
| 10s | 190/410 | 220 | 0 | +96.76 |
| 20s | 163/410 | 247 | 0 | -4.08 |
| 30s | 119/410 | 291 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 253 · loops: 417386 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
