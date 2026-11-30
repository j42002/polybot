# polybot report

Updated 2026-11-30 13:03 UTC | 6910 checkpoints logged | 6652 graded | 1404 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1356 settled rounds observed · 249 alerts (244 delivered) · **84 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 55/1324 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 72
2. **Model vs market accuracy (Brier, lower is better):** model 0.1574 vs market 0.1597 on 1356 rounds -> model sharper
3. **Simulated profit after fees:** -81.45 on 84 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.44 to +1.50
4. **Quote available at simulated tap (size not verified):** 5s 120/244 · 10s 117/244 · 20s 106/244 · 30s 84/244
5. **Max drawdown:** -138.50
6. **Loop health and missing data:** 127 runs, stalls over 5s 19/209496 loops, longest BTC price gap 21.8s · checks with no market quote 162/6638 (book fallback used 2690) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 84/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 84/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 144/244 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 84 tickets at every delay (right 37/84): 5s -104.56 · 10s -106.57 · 20s -95.45 · 30s -81.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 36, of which right 24/36. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1300 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1297 | 67.9% | 65.0% | +0.030 | +0.005 to +0.054 | $+384.76 | PASSES |
| Lean (bet the side BTC is on now) | 1300 | 67.5% | 67.0% | +0.005 | -0.020 to +0.030 | $+61.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 709 | 50.2% | 42.8% | +0.074 | +0.041 to +0.107 | $+527.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 349 | 64.5% | 51.9% | +0.126 | +0.076 to +0.176 | $+439.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2110 -> **model is sharper**

## 3:30 left (1334 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1326 | 65.4% | 63.9% | +0.015 | -0.008 to +0.039 | $+201.48 | NO EDGE |
| Lean (bet the side BTC is on now) | 1332 | 71.2% | 71.3% | -0.001 | -0.024 to +0.022 | $-13.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 788 | 39.0% | 36.2% | +0.028 | -0.002 to +0.058 | $+220.09 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 157 | 54.1% | 51.2% | +0.030 | -0.047 to +0.106 | $+46.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1879 vs market 0.1888 -> **model is sharper**

## 3:00 left (1341 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1331 | 66.2% | 62.9% | +0.033 | +0.011 to +0.055 | $+444.12 | PASSES |
| Lean (bet the side BTC is on now) | 1333 | 75.2% | 74.5% | +0.007 | -0.015 to +0.029 | $+92.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 860 | 34.7% | 31.3% | +0.033 | +0.007 to +0.060 | $+284.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 84.8% | 72.0% | +0.128 | +0.048 to +0.208 | $+101.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1666 vs market 0.1693 -> **model is sharper**

## 2:00 left (1348 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1268 | 59.9% | 58.2% | +0.017 | -0.003 to +0.037 | $+216.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 1240 | 82.0% | 79.9% | +0.021 | +0.001 to +0.041 | $+264.28 | PASSES |
| Edge (model beats the ask by 3c+) | 1002 | 22.4% | 21.0% | +0.013 | -0.007 to +0.034 | $+134.80 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1273 -> **market is sharper**

## 1:00 left (1329 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1002 | 48.7% | 47.0% | +0.017 | -0.003 to +0.036 | $+166.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 833 | 84.9% | 81.2% | +0.037 | +0.014 to +0.060 | $+308.65 | PASSES |
| Edge (model beats the ask by 3c+) | 1175 | 14.0% | 11.5% | +0.025 | +0.010 to +0.040 | $+294.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0884 vs market 0.0922 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1404, bias $-0.03, sd $0.44 (set BASIS_SD near 0)
- spot at open: n=1403, bias $-6.12, sd $21.14 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1599 | 809 | 55% | 56% |
| 60%-70% | 1449 | 864 | 65% | 69% |
| 70%-80% | 1229 | 806 | 75% | 80% |
| 80%-90% | 2364 | 1013 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1356 | 6472 | 0.1574 | 0.1597 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1404 (1356 with decision logging, v16+)
- Markets with a signal: 553
- Alerts attempted: 249 · delivered: 244 · delivery failed: 5
- Simulated fills (quote available, size not verified): 84
- Expired alerts: 160 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 222 markets, would have won 146, +120.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 116 markets, would have won 87, +262.11 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 219/244 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1396 · valid comparisons: 1324
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 42 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.25, typical gap $5.28, worst $23.86
- Coinbase would have named the wrong winner: 55/1324 (4.2%)
- Rounds settling within $10 of the target: 193, wrong winner 52 (27%)
- Rounds settling within $25 of the target: 489, wrong winner 55 (11%)
- Rounds settling within $50 of the target: 813, wrong winner 55 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 244 (goal: 300)
- Simulated paper trades: 84 · no-trade (expired/unconfirmed): 160
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 37/84 = 44% vs break-even 46.3% (price paid + fee)
- Paper P&L after fees: -81.45 at $10 a trade · max drawdown: -138.50

## Ticket speed (measured, not assumed)

- Tickets: 249
- Coinbase trade -> we received it: median 1043 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 120/244 | 124 | 0 | +3.64 |
| 10s | 117/244 | 127 | 0 | -33.99 |
| 20s | 106/244 | 138 | 0 | -14.98 |
| 30s | 84/244 | 160 | 0 | -81.45 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 127 · loops: 209496 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
