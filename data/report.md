# polybot report

Updated 2026-11-30 08:26 UTC | 6645 checkpoints logged | 6391 graded | 1348 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1300 settled rounds observed · 236 alerts (231 delivered) · **79 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 53/1268 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1581 vs market 0.1604 on 1300 rounds -> model sharper
3. **Simulated profit after fees:** -86.38 on 79 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.66 to +1.47
4. **Quote available at simulated tap (size not verified):** 5s 111/231 · 10s 108/231 · 20s 99/231 · 30s 79/231
5. **Max drawdown:** -137.78
6. **Loop health and missing data:** 122 runs, stalls over 5s 19/201247 loops, longest BTC price gap 21.8s · checks with no market quote 156/6373 (book fallback used 2564) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 79/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 79/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 135/230 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 78 tickets at every delay (right 33/78): 5s -116.44 · 10s -118.49 · 20s -107.37 · 30s -89.65. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 32, of which right 23/32. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1250 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1247 | 68.0% | 65.0% | +0.030 | +0.005 to +0.056 | $+379.25 | PASSES |
| Lean (bet the side BTC is on now) | 1250 | 67.3% | 67.0% | +0.003 | -0.023 to +0.028 | $+36.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 673 | 50.2% | 42.7% | +0.076 | +0.042 to +0.110 | $+509.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 331 | 65.0% | 51.6% | +0.133 | +0.082 to +0.184 | $+440.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2115 -> **model is sharper**

## 3:30 left (1279 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1271 | 65.1% | 63.7% | +0.015 | -0.009 to +0.038 | $+185.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 1277 | 70.9% | 71.2% | -0.002 | -0.026 to +0.022 | $-29.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 752 | 39.0% | 36.2% | +0.028 | -0.003 to +0.059 | $+208.92 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 154 | 54.5% | 51.2% | +0.033 | -0.044 to +0.111 | $+51.48 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1890 vs market 0.1899 -> **model is sharper**

## 3:00 left (1287 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1278 | 66.3% | 62.9% | +0.034 | +0.011 to +0.056 | $+431.06 | PASSES |
| Lean (bet the side BTC is on now) | 1280 | 75.2% | 74.5% | +0.007 | -0.016 to +0.029 | $+87.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 822 | 34.5% | 31.3% | +0.033 | +0.005 to +0.060 | $+268.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 75 | 84.0% | 72.2% | +0.118 | +0.035 to +0.202 | $+88.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1676 vs market 0.1705 -> **model is sharper**

## 2:00 left (1297 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1225 | 60.0% | 58.1% | +0.019 | -0.001 to +0.039 | $+228.85 | NO EDGE |
| Lean (bet the side BTC is on now) | 1197 | 82.0% | 79.9% | +0.021 | +0.001 to +0.042 | $+252.56 | PASSES |
| Edge (model beats the ask by 3c+) | 959 | 22.4% | 21.0% | +0.014 | -0.007 to +0.035 | $+138.05 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 40 | 85.0% | 73.7% | +0.113 | +0.003 to +0.224 | $+45.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1280 -> **market is sharper**

## 1:00 left (1278 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 966 | 48.6% | 47.0% | +0.015 | -0.004 to +0.035 | $+147.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 805 | 84.8% | 81.3% | +0.035 | +0.012 to +0.059 | $+283.42 | PASSES |
| Edge (model beats the ask by 3c+) | 1127 | 13.9% | 11.5% | +0.025 | +0.010 to +0.040 | $+279.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0890 vs market 0.0921 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1348, bias $-0.03, sd $0.44 (set BASIS_SD near 0)
- spot at open: n=1347, bias $-5.64, sd $21.00 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1539 | 780 | 55% | 56% |
| 60%-70% | 1396 | 835 | 65% | 70% |
| 70%-80% | 1179 | 777 | 75% | 79% |
| 80%-90% | 2266 | 973 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1300 | 6211 | 0.1581 | 0.1604 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1348 (1300 with decision logging, v16+)
- Markets with a signal: 528
- Alerts attempted: 236 · delivered: 231 · delivery failed: 5
- Simulated fills (quote available, size not verified): 79
- Expired alerts: 152 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 213 markets, would have won 142, +133.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 113 markets, would have won 84, +249.19 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 208/231 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1341 · valid comparisons: 1268
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.94, typical gap $5.14, worst $23.86
- Coinbase would have named the wrong winner: 53/1268 (4.2%)
- Rounds settling within $10 of the target: 187, wrong winner 50 (27%)
- Rounds settling within $25 of the target: 474, wrong winner 53 (11%)
- Rounds settling within $50 of the target: 782, wrong winner 53 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 231 (goal: 300)
- Simulated paper trades: 79 · no-trade (expired/unconfirmed): 152
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 34/79 = 43% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -86.38 at $10 a trade · max drawdown: -137.78

## Ticket speed (measured, not assumed)

- Tickets: 236
- Coinbase trade -> we received it: median 1023 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 111/231 | 120 | 0 | +17.91 |
| 10s | 108/231 | 123 | 0 | -19.76 |
| 20s | 99/231 | 132 | 0 | -0.33 |
| 30s | 79/231 | 152 | 0 | -86.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 122 · loops: 201247 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
