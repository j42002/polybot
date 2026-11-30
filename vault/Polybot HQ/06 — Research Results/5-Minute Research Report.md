---
polybot_auto: true
updated: 2026-11-30 01:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 01:59 UTC | 6286 checkpoints logged | 6053 graded | 1275 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1227 settled rounds observed · 220 alerts (215 delivered) · **70 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1199 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 65
2. **Model vs market accuracy (Brier, lower is better):** model 0.1585 vs market 0.1613 on 1227 rounds -> model sharper
3. **Simulated profit after fees:** -20.87 on 70 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.09 to +2.49
4. **Quote available at simulated tap (size not verified):** 5s 98/215 · 10s 96/215 · 20s 87/215 · 30s 70/215
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 115 runs, stalls over 5s 19/189697 loops, longest BTC price gap 21.8s · checks with no market quote 140/6014 (book fallback used 2407) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 70/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 70/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 127/215 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 70 tickets at every delay (right 32/70): 5s -49.56 · 10s -51.61 · 20s -40.49 · 30s -20.87. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 28, of which right 19/28. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1188 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1185 | 67.8% | 64.9% | +0.029 | +0.003 to +0.055 | $+340.35 | PASSES |
| Lean (bet the side BTC is on now) | 1188 | 67.3% | 67.0% | +0.003 | -0.023 to +0.029 | $+34.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 633 | 50.1% | 42.4% | +0.077 | +0.042 to +0.112 | $+485.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 313 | 64.2% | 51.4% | +0.128 | +0.075 to +0.181 | $+401.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2118 -> **model is sharper**

## 3:30 left (1213 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1206 | 65.2% | 63.6% | +0.015 | -0.009 to +0.040 | $+184.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 1211 | 70.9% | 71.2% | -0.003 | -0.028 to +0.021 | $-38.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 706 | 38.5% | 36.1% | +0.024 | -0.007 to +0.056 | $+172.93 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 143 | 54.5% | 51.5% | +0.030 | -0.050 to +0.111 | $+43.57 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1892 vs market 0.1900 -> **model is sharper**

## 3:00 left (1220 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1211 | 65.6% | 62.8% | +0.028 | +0.005 to +0.051 | $+339.86 | PASSES |
| Lean (bet the side BTC is on now) | 1213 | 75.2% | 74.4% | +0.007 | -0.016 to +0.031 | $+90.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 774 | 34.6% | 30.9% | +0.037 | +0.009 to +0.065 | $+286.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 68 | 83.8% | 71.9% | +0.120 | +0.031 to +0.208 | $+81.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1678 vs market 0.1712 -> **model is sharper**

## 2:00 left (1225 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1158 | 60.5% | 58.5% | +0.020 | -0.000 to +0.041 | $+235.65 | NO EDGE |
| Lean (bet the side BTC is on now) | 1134 | 81.8% | 79.9% | +0.019 | -0.002 to +0.040 | $+217.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 909 | 22.4% | 20.8% | +0.016 | -0.005 to +0.038 | $+148.49 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 35 | 85.7% | 73.7% | +0.120 | +0.006 to +0.234 | $+41.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1287 -> **market is sharper**

## 1:00 left (1207 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 909 | 48.4% | 47.0% | +0.014 | -0.007 to +0.034 | $+124.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 760 | 84.7% | 81.1% | +0.036 | +0.011 to +0.061 | $+273.13 | PASSES |
| Edge (model beats the ask by 3c+) | 1063 | 14.3% | 11.6% | +0.027 | +0.012 to +0.043 | $+291.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0894 vs market 0.0946 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1275, bias $-0.03, sd $0.46 (set BASIS_SD near 0)
- spot at open: n=1274, bias $-5.31, sd $21.08 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1474 | 742 | 55% | 56% |
| 60%-70% | 1325 | 792 | 65% | 70% |
| 70%-80% | 1109 | 729 | 75% | 80% |
| 80%-90% | 2134 | 915 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1227 | 5873 | 0.1585 | 0.1613 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1275 (1227 with decision logging, v16+)
- Markets with a signal: 493
- Alerts attempted: 220 · delivered: 215 · delivery failed: 5
- Simulated fills (quote available, size not verified): 70
- Expired alerts: 145 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 195 markets, would have won 127, +101.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 107 markets, would have won 79, +231.78 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 13 markets, would have won 10, +20.79 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 195/215 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1264 · valid comparisons: 1199
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 38 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.54, typical gap $4.92, worst $23.86
- Coinbase would have named the wrong winner: 48/1199 (4.0%)
- Rounds settling within $10 of the target: 183, wrong winner 47 (26%)
- Rounds settling within $25 of the target: 455, wrong winner 48 (11%)
- Rounds settling within $50 of the target: 740, wrong winner 48 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 215 (goal: 300)
- Simulated paper trades: 70 · no-trade (expired/unconfirmed): 145
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/70 = 46% vs break-even 47.2% (price paid + fee)
- Paper P&L after fees: -20.87 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 220
- Coinbase trade -> we received it: median 1022 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 98/215 | 117 | 0 | +53.06 |
| 10s | 96/215 | 119 | 0 | +23.81 |
| 20s | 87/215 | 128 | 0 | +43.24 |
| 30s | 70/215 | 145 | 0 | -20.87 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 115 · loops: 189697 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
