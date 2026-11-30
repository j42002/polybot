# polybot report

Updated 2026-11-30 07:31 UTC | 6594 checkpoints logged | 6341 graded | 1337 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1289 settled rounds observed · 232 alerts (227 delivered) · **75 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 53/1257 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1578 vs market 0.1598 on 1289 rounds -> model sharper
3. **Simulated profit after fees:** -57.47 on 75 trades of $10 · win rate 44% vs break-even 47%, 95% range per trade -3.43 to +1.90
4. **Quote available at simulated tap (size not verified):** 5s 107/227 · 10s 104/227 · 20s 95/227 · 30s 75/227
5. **Max drawdown:** -111.62
6. **Loop health and missing data:** 121 runs, stalls over 5s 19/199597 loops, longest BTC price gap 21.8s · checks with no market quote 155/6322 (book fallback used 2545) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 75/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 75/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 135/227 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 75 tickets at every delay (right 33/75): 5s -84.73 · 10s -86.78 · 20s -75.66 · 30s -57.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 32, of which right 23/32. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1240 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1237 | 68.2% | 65.0% | +0.033 | +0.007 to +0.058 | $+405.40 | PASSES |
| Lean (bet the side BTC is on now) | 1240 | 67.4% | 67.0% | +0.004 | -0.021 to +0.030 | $+55.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 666 | 50.3% | 42.8% | +0.075 | +0.041 to +0.109 | $+500.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 331 | 65.0% | 51.6% | +0.133 | +0.082 to +0.184 | $+440.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2108 -> **model is sharper**

## 3:30 left (1269 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1261 | 65.4% | 63.7% | +0.017 | -0.007 to +0.041 | $+214.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 1267 | 71.1% | 71.2% | -0.001 | -0.025 to +0.023 | $-16.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 743 | 38.8% | 36.2% | +0.025 | -0.006 to +0.056 | $+186.81 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 150 | 55.3% | 51.4% | +0.040 | -0.039 to +0.118 | $+59.50 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1884 vs market 0.1887 -> **model is sharper**

## 3:00 left (1277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1268 | 66.1% | 62.9% | +0.032 | +0.009 to +0.054 | $+400.52 | PASSES |
| Lean (bet the side BTC is on now) | 1270 | 75.2% | 74.5% | +0.007 | -0.015 to +0.030 | $+93.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 814 | 34.5% | 31.4% | +0.032 | +0.004 to +0.059 | $+256.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 75 | 84.0% | 72.2% | +0.118 | +0.035 to +0.202 | $+88.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1673 vs market 0.1701 -> **model is sharper**

## 2:00 left (1287 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1216 | 60.0% | 58.1% | +0.019 | -0.002 to +0.039 | $+225.52 | NO EDGE |
| Lean (bet the side BTC is on now) | 1188 | 82.0% | 79.9% | +0.020 | -0.000 to +0.041 | $+243.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 953 | 22.5% | 21.1% | +0.014 | -0.007 to +0.035 | $+133.25 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 40 | 85.0% | 73.7% | +0.113 | +0.003 to +0.224 | $+45.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1276 -> **market is sharper**

## 1:00 left (1268 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 959 | 48.4% | 47.0% | +0.014 | -0.006 to +0.034 | $+135.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 800 | 84.9% | 81.3% | +0.036 | +0.012 to +0.059 | $+284.20 | PASSES |
| Edge (model beats the ask by 3c+) | 1117 | 13.9% | 11.5% | +0.024 | +0.009 to +0.039 | $+268.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0892 vs market 0.0920 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1337, bias $-0.03, sd $0.45 (set BASIS_SD near 0)
- spot at open: n=1336, bias $-5.63, sd $21.06 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1524 | 771 | 55% | 56% |
| 60%-70% | 1385 | 827 | 65% | 70% |
| 70%-80% | 1171 | 770 | 75% | 80% |
| 80%-90% | 2250 | 964 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1289 | 6161 | 0.1578 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1337 (1289 with decision logging, v16+)
- Markets with a signal: 524
- Alerts attempted: 232 · delivered: 227 · delivery failed: 5
- Simulated fills (quote available, size not verified): 75
- Expired alerts: 152 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 213 markets, would have won 142, +133.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 112 markets, would have won 83, +244.53 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 205/227 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1330 · valid comparisons: 1257
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.87, typical gap $5.07, worst $23.86
- Coinbase would have named the wrong winner: 53/1257 (4.2%)
- Rounds settling within $10 of the target: 187, wrong winner 50 (27%)
- Rounds settling within $25 of the target: 472, wrong winner 53 (11%)
- Rounds settling within $50 of the target: 777, wrong winner 53 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 227 (goal: 300)
- Simulated paper trades: 75 · no-trade (expired/unconfirmed): 152
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 33/75 = 44% vs break-even 46.7% (price paid + fee)
- Paper P&L after fees: -57.47 at $10 a trade · max drawdown: -111.62

## Ticket speed (measured, not assumed)

- Tickets: 232
- Coinbase trade -> we received it: median 1022 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 107/227 | 120 | 0 | +44.10 |
| 10s | 104/227 | 123 | 0 | +6.43 |
| 20s | 95/227 | 132 | 0 | +25.86 |
| 30s | 75/227 | 152 | 0 | -57.47 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 121 · loops: 199597 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
