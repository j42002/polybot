---
polybot_auto: true
updated: 2026-11-30 10:17 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 10:17 UTC | 6750 checkpoints logged | 6492 graded | 1370 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1322 settled rounds observed · 240 alerts (235 delivered) · **80 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 54/1290 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1578 vs market 0.1599 on 1322 rounds -> model sharper
3. **Simulated profit after fees:** -79.54 on 80 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.53 to +1.54
4. **Quote available at simulated tap (size not verified):** 5s 114/235 · 10s 111/235 · 20s 101/235 · 30s 80/235
5. **Max drawdown:** -137.78
6. **Loop health and missing data:** 124 runs, stalls over 5s 19/204547 loops, longest BTC price gap 21.8s · checks with no market quote 159/6478 (book fallback used 2609) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 80/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 80/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 138/235 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 80 tickets at every delay (right 35/80): 5s -103.17 · 10s -105.22 · 20s -94.10 · 30s -79.54. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 34, of which right 23/34. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1270 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1267 | 68.0% | 65.0% | +0.030 | +0.005 to +0.055 | $+379.61 | PASSES |
| Lean (bet the side BTC is on now) | 1270 | 67.2% | 67.0% | +0.002 | -0.023 to +0.027 | $+25.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 690 | 50.1% | 42.7% | +0.075 | +0.041 to +0.108 | $+514.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 338 | 64.8% | 51.9% | +0.129 | +0.078 to +0.180 | $+436.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2115 -> **model is sharper**

## 3:30 left (1300 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1292 | 65.2% | 63.8% | +0.015 | -0.009 to +0.039 | $+192.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 1298 | 71.0% | 71.3% | -0.002 | -0.026 to +0.021 | $-30.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 763 | 38.9% | 36.2% | +0.028 | -0.003 to +0.058 | $+209.95 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 154 | 54.5% | 51.2% | +0.033 | -0.044 to +0.111 | $+51.48 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1886 vs market 0.1893 -> **model is sharper**

## 3:00 left (1307 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1298 | 66.1% | 62.8% | +0.033 | +0.011 to +0.055 | $+425.22 | PASSES |
| Lean (bet the side BTC is on now) | 1300 | 75.2% | 74.5% | +0.006 | -0.016 to +0.029 | $+80.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 833 | 34.2% | 31.2% | +0.030 | +0.003 to +0.057 | $+248.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 75 | 84.0% | 72.2% | +0.118 | +0.035 to +0.202 | $+88.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1673 vs market 0.1695 -> **model is sharper**

## 2:00 left (1317 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1242 | 59.9% | 58.1% | +0.018 | -0.002 to +0.037 | $+218.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 1214 | 82.0% | 79.9% | +0.020 | -0.000 to +0.040 | $+244.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 978 | 22.4% | 21.0% | +0.014 | -0.007 to +0.035 | $+136.56 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 41 | 85.4% | 73.5% | +0.119 | +0.011 to +0.227 | $+48.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1277 -> **market is sharper**

## 1:00 left (1298 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 976 | 48.7% | 47.0% | +0.016 | -0.003 to +0.036 | $+160.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 813 | 84.9% | 81.3% | +0.036 | +0.012 to +0.059 | $+289.85 | PASSES |
| Edge (model beats the ask by 3c+) | 1147 | 13.8% | 11.4% | +0.024 | +0.009 to +0.039 | $+276.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0883 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1370, bias $-0.03, sd $0.44 (set BASIS_SD near 0)
- spot at open: n=1369, bias $-5.90, sd $21.25 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1551 | 787 | 55% | 56% |
| 60%-70% | 1417 | 846 | 65% | 69% |
| 70%-80% | 1202 | 790 | 75% | 79% |
| 80%-90% | 2311 | 989 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1322 | 6312 | 0.1578 | 0.1599 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1370 (1322 with decision logging, v16+)
- Markets with a signal: 536
- Alerts attempted: 240 · delivered: 235 · delivery failed: 5
- Simulated fills (quote available, size not verified): 80
- Expired alerts: 155 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 215 markets, would have won 143, +130.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 114 markets, would have won 85, +252.47 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 211/235 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1363 · valid comparisons: 1290
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.08, typical gap $5.21, worst $23.86
- Coinbase would have named the wrong winner: 54/1290 (4.2%)
- Rounds settling within $10 of the target: 189, wrong winner 51 (27%)
- Rounds settling within $25 of the target: 477, wrong winner 54 (11%)
- Rounds settling within $50 of the target: 793, wrong winner 54 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 235 (goal: 300)
- Simulated paper trades: 80 · no-trade (expired/unconfirmed): 155
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 35/80 = 44% vs break-even 46.4% (price paid + fee)
- Paper P&L after fees: -79.54 at $10 a trade · max drawdown: -137.78

## Ticket speed (measured, not assumed)

- Tickets: 240
- Coinbase trade -> we received it: median 1027 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 114/235 | 121 | 0 | +4.85 |
| 10s | 111/235 | 124 | 0 | -32.82 |
| 20s | 101/235 | 134 | 0 | -3.04 |
| 30s | 80/235 | 155 | 0 | -79.54 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 124 · loops: 204547 · loops over 5s: 19 (0.01%)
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
