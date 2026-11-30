# polybot report

Updated 2026-11-30 12:07 UTC | 6856 checkpoints logged | 6594 graded | 1392 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1344 settled rounds observed · 246 alerts (241 delivered) · **83 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 54/1312 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1574 vs market 0.1600 on 1344 rounds -> model sharper
3. **Simulated profit after fees:** -71.02 on 83 trades of $10 · win rate 45% vs break-even 46%, 95% range per trade -3.34 to +1.63
4. **Quote available at simulated tap (size not verified):** 5s 118/241 · 10s 115/241 · 20s 104/241 · 30s 83/241
5. **Max drawdown:** -138.50
6. **Loop health and missing data:** 126 runs, stalls over 5s 19/207846 loops, longest BTC price gap 21.8s · checks with no market quote 162/6584 (book fallback used 2672) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 83/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 83/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 143/241 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 83 tickets at every delay (right 37/83): 5s -94.09 · 10s -96.14 · 20s -85.02 · 30s -71.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 35, of which right 24/35. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1288 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1285 | 67.8% | 65.0% | +0.028 | +0.003 to +0.053 | $+362.87 | PASSES |
| Lean (bet the side BTC is on now) | 1288 | 67.4% | 67.0% | +0.004 | -0.021 to +0.029 | $+48.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 701 | 50.4% | 42.7% | +0.076 | +0.043 to +0.110 | $+536.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 343 | 65.0% | 51.9% | +0.131 | +0.080 to +0.181 | $+448.75 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2114 -> **model is sharper**

## 3:30 left (1322 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1314 | 65.4% | 63.8% | +0.015 | -0.008 to +0.039 | $+202.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 1320 | 71.2% | 71.2% | -0.000 | -0.024 to +0.023 | $-4.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 780 | 39.2% | 36.1% | +0.031 | +0.001 to +0.061 | $+240.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 157 | 54.1% | 51.2% | +0.030 | -0.047 to +0.106 | $+46.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1879 vs market 0.1893 -> **model is sharper**

## 3:00 left (1329 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1320 | 66.2% | 62.8% | +0.034 | +0.012 to +0.056 | $+449.55 | PASSES |
| Lean (bet the side BTC is on now) | 1322 | 75.3% | 74.5% | +0.008 | -0.014 to +0.030 | $+103.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 850 | 34.7% | 31.4% | +0.033 | +0.007 to +0.060 | $+284.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 78 | 84.6% | 71.9% | +0.127 | +0.046 to +0.208 | $+98.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1666 vs market 0.1694 -> **model is sharper**

## 2:00 left (1337 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1259 | 59.8% | 58.2% | +0.016 | -0.004 to +0.036 | $+202.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 1231 | 82.0% | 79.9% | +0.021 | +0.001 to +0.042 | $+264.17 | PASSES |
| Edge (model beats the ask by 3c+) | 992 | 22.5% | 21.0% | +0.015 | -0.006 to +0.035 | $+145.88 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1294 vs market 0.1276 -> **market is sharper**

## 1:00 left (1318 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 994 | 48.6% | 47.0% | +0.016 | -0.003 to +0.036 | $+159.95 | NO EDGE |
| Lean (bet the side BTC is on now) | 827 | 84.9% | 81.1% | +0.037 | +0.014 to +0.061 | $+309.11 | PASSES |
| Edge (model beats the ask by 3c+) | 1164 | 14.1% | 11.5% | +0.026 | +0.011 to +0.041 | $+304.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0883 vs market 0.0926 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1392, bias $-0.03, sd $0.44 (set BASIS_SD near 0)
- spot at open: n=1391, bias $-6.03, sd $21.18 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1586 | 802 | 55% | 56% |
| 60%-70% | 1435 | 856 | 65% | 70% |
| 70%-80% | 1217 | 799 | 75% | 80% |
| 80%-90% | 2345 | 1004 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1344 | 6414 | 0.1574 | 0.16 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1392 (1344 with decision logging, v16+)
- Markets with a signal: 546
- Alerts attempted: 246 · delivered: 241 · delivery failed: 5
- Simulated fills (quote available, size not verified): 83
- Expired alerts: 158 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 219 markets, would have won 145, +128.21 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 115 markets, would have won 86, +256.44 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 216/241 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1385 · valid comparisons: 1312
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.18, typical gap $5.24, worst $23.86
- Coinbase would have named the wrong winner: 54/1312 (4.1%)
- Rounds settling within $10 of the target: 191, wrong winner 51 (27%)
- Rounds settling within $25 of the target: 485, wrong winner 54 (11%)
- Rounds settling within $50 of the target: 808, wrong winner 54 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 241 (goal: 300)
- Simulated paper trades: 83 · no-trade (expired/unconfirmed): 158
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 37/83 = 45% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -71.02 at $10 a trade · max drawdown: -138.50

## Ticket speed (measured, not assumed)

- Tickets: 246
- Coinbase trade -> we received it: median 1043 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 118/241 | 123 | 0 | +24.70 |
| 10s | 115/241 | 126 | 0 | -12.97 |
| 20s | 104/241 | 137 | 0 | +6.04 |
| 30s | 83/241 | 158 | 0 | -71.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 126 · loops: 207846 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
