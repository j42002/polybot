# polybot report

Updated 2026-11-30 15:49 UTC | 7072 checkpoints logged | 6811 graded | 1437 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1389 settled rounds observed · 253 alerts (248 delivered) · **86 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1355 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 74
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1598 on 1389 rounds -> model sharper
3. **Simulated profit after fees:** -77.47 on 86 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.35 to +1.54
4. **Quote available at simulated tap (size not verified):** 5s 124/248 · 10s 121/248 · 20s 110/248 · 30s 86/248
5. **Max drawdown:** -140.03
6. **Loop health and missing data:** 130 runs, stalls over 5s 19/214446 loops, longest BTC price gap 21.8s · checks with no market quote 164/6800 (book fallback used 2751) · bad close samples 32 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 86/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 86/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 145/247 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 86 tickets at every delay (right 38/86): 5s -99.28 · 10s -101.29 · 20s -90.17 · 30s -77.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 37, of which right 24/37. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1329 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1326 | 67.9% | 65.1% | +0.027 | +0.003 to +0.052 | $+363.43 | PASSES |
| Lean (bet the side BTC is on now) | 1329 | 67.5% | 67.1% | +0.004 | -0.021 to +0.028 | $+50.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 727 | 49.7% | 42.4% | +0.072 | +0.040 to +0.105 | $+525.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 353 | 64.3% | 51.8% | +0.125 | +0.075 to +0.175 | $+440.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2106 -> **model is sharper**

## 3:30 left (1367 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1359 | 65.4% | 63.9% | +0.015 | -0.008 to +0.038 | $+201.55 | NO EDGE |
| Lean (bet the side BTC is on now) | 1365 | 71.0% | 71.3% | -0.003 | -0.026 to +0.020 | $-46.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 802 | 39.2% | 36.1% | +0.030 | +0.001 to +0.060 | $+244.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 157 | 54.1% | 51.2% | +0.030 | -0.047 to +0.106 | $+46.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1876 vs market 0.1887 -> **model is sharper**

## 3:00 left (1374 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1363 | 66.1% | 62.8% | +0.033 | +0.011 to +0.055 | $+447.57 | PASSES |
| Lean (bet the side BTC is on now) | 1365 | 75.1% | 74.5% | +0.006 | -0.016 to +0.028 | $+79.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 880 | 34.7% | 31.3% | +0.034 | +0.008 to +0.060 | $+299.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 85.2% | 72.1% | +0.131 | +0.053 to +0.209 | $+106.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1670 vs market 0.1695 -> **model is sharper**

## 2:00 left (1381 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1298 | 60.2% | 58.4% | +0.018 | -0.001 to +0.038 | $+233.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 1269 | 82.0% | 79.8% | +0.022 | +0.002 to +0.042 | $+277.57 | PASSES |
| Edge (model beats the ask by 3c+) | 1028 | 22.7% | 20.9% | +0.017 | -0.003 to +0.038 | $+178.20 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1281 -> **market is sharper**

## 1:00 left (1360 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1023 | 48.6% | 47.1% | +0.015 | -0.004 to +0.034 | $+155.85 | NO EDGE |
| Lean (bet the side BTC is on now) | 849 | 84.8% | 81.2% | +0.036 | +0.013 to +0.059 | $+302.11 | PASSES |
| Edge (model beats the ask by 3c+) | 1206 | 13.9% | 11.5% | +0.024 | +0.009 to +0.039 | $+290.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0888 vs market 0.0921 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1437, bias $-0.03, sd $0.43 (set BASIS_SD near 0)
- spot at open: n=1436, bias $-6.32, sd $22.33 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1635 | 826 | 55% | 56% |
| 60%-70% | 1477 | 884 | 65% | 69% |
| 70%-80% | 1260 | 830 | 75% | 80% |
| 80%-90% | 2428 | 1040 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1389 | 6631 | 0.1575 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1437 (1389 with decision logging, v16+)
- Markets with a signal: 559
- Alerts attempted: 253 · delivered: 248 · delivery failed: 5
- Simulated fills (quote available, size not verified): 86
- Expired alerts: 162 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 224 markets, would have won 148, +127.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 117 markets, would have won 88, +265.01 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 222/248 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1429 · valid comparisons: 1355
- Missing/untrusted: 32 sampling gaps (>6s hole or <20 samples), 42 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.39, typical gap $5.32, worst $23.86
- Coinbase would have named the wrong winner: 56/1355 (4.1%)
- Rounds settling within $10 of the target: 195, wrong winner 52 (27%)
- Rounds settling within $25 of the target: 494, wrong winner 56 (11%)
- Rounds settling within $50 of the target: 823, wrong winner 56 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 247 (goal: 300)
- Simulated paper trades: 86 · no-trade (expired/unconfirmed): 161
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/86 = 44% vs break-even 46.4% (price paid + fee)
- Paper P&L after fees: -77.47 at $10 a trade · max drawdown: -140.03

## Ticket speed (measured, not assumed)

- Tickets: 253
- Coinbase trade -> we received it: median 1043 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 123/247 | 124 | 0 | -1.63 |
| 10s | 120/247 | 127 | 0 | -39.26 |
| 20s | 109/247 | 138 | 0 | -20.25 |
| 30s | 86/247 | 161 | 0 | -77.47 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 130 · loops: 214446 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
