# polybot report

Updated 2026-11-30 18:35 UTC | 7222 checkpoints logged | 6957 graded | 1467 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1419 settled rounds observed · 262 alerts (257 delivered) · **88 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1382 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 79
2. **Model vs market accuracy (Brier, lower is better):** model 0.1580 vs market 0.1606 on 1419 rounds -> model sharper
3. **Simulated profit after fees:** -98.67 on 88 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.53 to +1.29
4. **Quote available at simulated tap (size not verified):** 5s 130/257 · 10s 126/257 · 20s 114/257 · 30s 88/257
5. **Max drawdown:** -146.80
6. **Loop health and missing data:** 133 runs, stalls over 5s 19/219395 loops, longest BTC price gap 21.8s · checks with no market quote 168/6950 (book fallback used 2808) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 88/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 88/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 149/257 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 88 tickets at every delay (right 38/88): 5s -120.49 · 10s -122.50 · 20s -111.45 · 30s -98.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 42, of which right 26/42. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1355 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1352 | 67.6% | 65.1% | +0.025 | +0.001 to +0.050 | $+343.30 | PASSES |
| Lean (bet the side BTC is on now) | 1355 | 67.4% | 67.1% | +0.003 | -0.021 to +0.028 | $+43.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 744 | 49.2% | 42.3% | +0.069 | +0.037 to +0.102 | $+515.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 359 | 63.8% | 51.8% | +0.120 | +0.071 to +0.170 | $+432.03 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2109 -> **model is sharper**

## 3:30 left (1397 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1389 | 65.3% | 63.9% | +0.014 | -0.009 to +0.037 | $+195.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 1395 | 70.9% | 71.3% | -0.004 | -0.027 to +0.019 | $-52.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 820 | 39.0% | 36.1% | +0.030 | +0.000 to +0.059 | $+243.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 164 | 54.3% | 51.1% | +0.032 | -0.043 to +0.106 | $+52.20 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1883 vs market 0.1893 -> **model is sharper**

## 3:00 left (1404 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1393 | 66.0% | 62.8% | +0.032 | +0.011 to +0.053 | $+445.71 | PASSES |
| Lean (bet the side BTC is on now) | 1395 | 75.0% | 74.4% | +0.005 | -0.016 to +0.027 | $+76.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 897 | 34.4% | 31.2% | +0.032 | +0.006 to +0.058 | $+288.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 82 | 85.4% | 72.0% | +0.134 | +0.057 to +0.211 | $+109.86 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1676 vs market 0.1700 -> **model is sharper**

## 2:00 left (1411 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1325 | 60.4% | 58.5% | +0.018 | -0.001 to +0.038 | $+243.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 1296 | 81.8% | 79.8% | +0.020 | +0.000 to +0.040 | $+262.41 | PASSES |
| Edge (model beats the ask by 3c+) | 1051 | 22.7% | 21.0% | +0.017 | -0.003 to +0.037 | $+182.83 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1293 -> **market is sharper**

## 1:00 left (1390 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1043 | 48.9% | 47.0% | +0.019 | +0.000 to +0.038 | $+202.14 | PASSES |
| Lean (bet the side BTC is on now) | 866 | 84.8% | 81.2% | +0.035 | +0.012 to +0.058 | $+304.78 | PASSES |
| Edge (model beats the ask by 3c+) | 1234 | 14.0% | 11.5% | +0.025 | +0.010 to +0.039 | $+307.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0890 vs market 0.0931 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1467, bias $-0.03, sd $0.43 (set BASIS_SD near 0)
- spot at open: n=1466, bias $-6.34, sd $22.30 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1670 | 846 | 55% | 56% |
| 60%-70% | 1518 | 904 | 65% | 69% |
| 70%-80% | 1284 | 848 | 75% | 80% |
| 80%-90% | 2474 | 1064 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1419 | 6777 | 0.158 | 0.1606 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1467 (1419 with decision logging, v16+)
- Markets with a signal: 572
- Alerts attempted: 262 · delivered: 257 · delivery failed: 5
- Simulated fills (quote available, size not verified): 88
- Expired alerts: 169 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 226 markets, would have won 149, +127.80 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 119 markets, would have won 90, +272.65 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 230/257 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1461 · valid comparisons: 1382
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 46 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.43, typical gap $5.29, worst $23.86
- Coinbase would have named the wrong winner: 56/1382 (4.1%)
- Rounds settling within $10 of the target: 198, wrong winner 52 (26%)
- Rounds settling within $25 of the target: 499, wrong winner 56 (11%)
- Rounds settling within $50 of the target: 834, wrong winner 56 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 257 (goal: 300)
- Simulated paper trades: 88 · no-trade (expired/unconfirmed): 169
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/88 = 43% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -98.67 at $10 a trade · max drawdown: -146.80

## Ticket speed (measured, not assumed)

- Tickets: 262
- Coinbase trade -> we received it: median 1040 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 130/257 | 127 | 0 | -34.14 |
| 10s | 126/257 | 131 | 0 | -61.19 |
| 20s | 114/257 | 143 | 0 | -51.39 |
| 30s | 88/257 | 169 | 0 | -98.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 133 · loops: 219395 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
