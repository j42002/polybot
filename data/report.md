# polybot report

Updated 2026-11-30 20:26 UTC | 7322 checkpoints logged | 7053 graded | 1487 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1439 settled rounds observed · 264 alerts (259 delivered) · **88 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 57/1402 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 81
2. **Model vs market accuracy (Brier, lower is better):** model 0.1583 vs market 0.1610 on 1439 rounds -> model sharper
3. **Simulated profit after fees:** -98.67 on 88 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.53 to +1.29
4. **Quote available at simulated tap (size not verified):** 5s 130/259 · 10s 126/259 · 20s 114/259 · 30s 88/259
5. **Max drawdown:** -146.80
6. **Loop health and missing data:** 135 runs, stalls over 5s 19/222695 loops, longest BTC price gap 21.8s · checks with no market quote 172/7050 (book fallback used 2853) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 88/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 88/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 151/259 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 88 tickets at every delay (right 38/88): 5s -120.49 · 10s -122.50 · 20s -111.45 · 30s -98.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 42, of which right 26/42. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1371 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1368 | 67.5% | 65.1% | +0.024 | -0.001 to +0.048 | $+321.52 | NO EDGE |
| Lean (bet the side BTC is on now) | 1371 | 67.3% | 67.1% | +0.002 | -0.022 to +0.027 | $+31.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 749 | 49.0% | 42.2% | +0.068 | +0.036 to +0.100 | $+508.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 360 | 63.9% | 51.7% | +0.121 | +0.072 to +0.171 | $+437.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2113 -> **model is sharper**

## 3:30 left (1417 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1409 | 65.4% | 63.9% | +0.015 | -0.008 to +0.037 | $+205.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 1415 | 70.8% | 71.2% | -0.004 | -0.027 to +0.018 | $-60.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 832 | 39.5% | 36.1% | +0.034 | +0.005 to +0.064 | $+285.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 169 | 55.6% | 51.2% | +0.044 | -0.029 to +0.117 | $+74.54 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1886 vs market 0.1903 -> **model is sharper**

## 3:00 left (1424 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1413 | 66.1% | 62.9% | +0.032 | +0.010 to +0.053 | $+447.90 | PASSES |
| Lean (bet the side BTC is on now) | 1415 | 74.9% | 74.4% | +0.005 | -0.017 to +0.026 | $+66.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 909 | 34.4% | 31.2% | +0.032 | +0.006 to +0.058 | $+294.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 83 | 85.5% | 71.9% | +0.136 | +0.060 to +0.213 | $+113.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1679 vs market 0.1703 -> **model is sharper**

## 2:00 left (1431 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1345 | 60.5% | 58.5% | +0.020 | +0.001 to +0.039 | $+271.26 | PASSES |
| Lean (bet the side BTC is on now) | 1315 | 81.7% | 79.8% | +0.020 | -0.000 to +0.039 | $+257.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1063 | 22.8% | 21.0% | +0.018 | -0.002 to +0.038 | $+188.77 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 43 | 86.0% | 73.1% | +0.129 | +0.025 to +0.233 | $+55.60 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1292 -> **market is sharper**

## 1:00 left (1410 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1058 | 48.7% | 46.8% | +0.019 | +0.000 to +0.038 | $+201.63 | PASSES |
| Lean (bet the side BTC is on now) | 877 | 84.6% | 81.3% | +0.033 | +0.010 to +0.056 | $+291.16 | PASSES |
| Edge (model beats the ask by 3c+) | 1253 | 14.0% | 11.5% | +0.025 | +0.011 to +0.040 | $+314.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0894 vs market 0.0935 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1487, bias $-0.03, sd $0.42 (set BASIS_SD near 0)
- spot at open: n=1486, bias $-6.50, sd $22.25 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1685 | 854 | 55% | 56% |
| 60%-70% | 1547 | 918 | 65% | 69% |
| 70%-80% | 1300 | 858 | 75% | 80% |
| 80%-90% | 2510 | 1080 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1439 | 6873 | 0.1583 | 0.161 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1487 (1439 with decision logging, v16+)
- Markets with a signal: 579
- Alerts attempted: 264 · delivered: 259 · delivery failed: 5
- Simulated fills (quote available, size not verified): 88
- Expired alerts: 171 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 227 markets, would have won 150, +131.08 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 123 markets, would have won 94, +291.42 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 232/259 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1483 · valid comparisons: 1402
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 48 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.46, typical gap $5.26, worst $23.86
- Coinbase would have named the wrong winner: 57/1402 (4.1%)
- Rounds settling within $10 of the target: 200, wrong winner 53 (26%)
- Rounds settling within $25 of the target: 506, wrong winner 57 (11%)
- Rounds settling within $50 of the target: 843, wrong winner 57 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 259 (goal: 300)
- Simulated paper trades: 88 · no-trade (expired/unconfirmed): 171
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/88 = 43% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -98.67 at $10 a trade · max drawdown: -146.80

## Ticket speed (measured, not assumed)

- Tickets: 264
- Coinbase trade -> we received it: median 1040 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 130/259 | 129 | 0 | -34.14 |
| 10s | 126/259 | 133 | 0 | -61.19 |
| 20s | 114/259 | 145 | 0 | -51.39 |
| 30s | 88/259 | 171 | 0 | -98.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 135 · loops: 222695 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
