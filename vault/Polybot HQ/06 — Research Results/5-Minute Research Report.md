---
polybot_auto: true
updated: 2026-12-01 01:30 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-01 01:02 UTC | 7583 checkpoints logged | 7310 graded | 1541 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1493 settled rounds observed · 270 alerts (265 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 59/1456 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 82
2. **Model vs market accuracy (Brier, lower is better):** model 0.1582 vs market 0.1602 on 1493 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 134/265 · 10s 129/265 · 20s 116/265 · 30s 89/265
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 140 runs, stalls over 5s 19/230945 loops, longest BTC price gap 21.8s · checks with no market quote 173/7311 (book fallback used 2973) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 154/265 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 45, of which right 27/45. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1424 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1421 | 67.6% | 65.1% | +0.024 | +0.000 to +0.048 | $+343.27 | PASSES |
| Lean (bet the side BTC is on now) | 1424 | 67.4% | 67.2% | +0.002 | -0.022 to +0.026 | $+32.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 785 | 48.2% | 41.9% | +0.062 | +0.031 to +0.094 | $+489.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 371 | 63.6% | 51.8% | +0.118 | +0.069 to +0.167 | $+438.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2104 -> **model is sharper**

## 3:30 left (1470 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1462 | 65.5% | 64.1% | +0.014 | -0.008 to +0.037 | $+209.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 1468 | 71.0% | 71.4% | -0.003 | -0.025 to +0.019 | $-46.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 869 | 38.7% | 35.7% | +0.030 | +0.001 to +0.059 | $+260.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 172 | 55.2% | 51.1% | +0.041 | -0.031 to +0.114 | $+71.05 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1879 vs market 0.1888 -> **model is sharper**

## 3:00 left (1475 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1464 | 66.3% | 63.1% | +0.032 | +0.011 to +0.053 | $+468.44 | PASSES |
| Lean (bet the side BTC is on now) | 1466 | 75.1% | 74.6% | +0.005 | -0.016 to +0.026 | $+72.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 950 | 33.9% | 30.9% | +0.030 | +0.005 to +0.056 | $+288.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 85.7% | 71.8% | +0.140 | +0.064 to +0.215 | $+117.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1676 vs market 0.1697 -> **model is sharper**

## 2:00 left (1481 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1390 | 60.6% | 58.5% | +0.022 | +0.003 to +0.041 | $+304.32 | PASSES |
| Lean (bet the side BTC is on now) | 1360 | 81.7% | 80.0% | +0.017 | -0.002 to +0.037 | $+235.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1112 | 22.3% | 20.8% | +0.015 | -0.004 to +0.034 | $+165.55 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1280 -> **market is sharper**

## 1:00 left (1460 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1090 | 48.6% | 46.5% | +0.021 | +0.003 to +0.040 | $+231.14 | PASSES |
| Lean (bet the side BTC is on now) | 902 | 84.3% | 81.1% | +0.032 | +0.009 to +0.054 | $+287.81 | PASSES |
| Edge (model beats the ask by 3c+) | 1298 | 13.9% | 11.4% | +0.025 | +0.011 to +0.039 | $+320.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0902 vs market 0.0933 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1541, bias $-0.02, sd $0.42 (set BASIS_SD near 0)
- spot at open: n=1540, bias $-6.46, sd $22.30 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1746 | 884 | 55% | 56% |
| 60%-70% | 1598 | 950 | 65% | 69% |
| 70%-80% | 1353 | 891 | 75% | 80% |
| 80%-90% | 2602 | 1122 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1493 | 7130 | 0.1582 | 0.1602 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1541 (1493 with decision logging, v16+)
- Markets with a signal: 595
- Alerts attempted: 270 · delivered: 265 · delivery failed: 5
- Simulated fills (quote available, size not verified): 89
- Expired alerts: 176 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 232 markets, would have won 152, +125.12 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 128 markets, would have won 98, +301.39 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 237/265 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1538 · valid comparisons: 1456
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 49 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.38, typical gap $5.25, worst $23.86
- Coinbase would have named the wrong winner: 59/1456 (4.1%)
- Rounds settling within $10 of the target: 206, wrong winner 55 (27%)
- Rounds settling within $25 of the target: 520, wrong winner 59 (11%)
- Rounds settling within $50 of the target: 864, wrong winner 59 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 265 (goal: 300)
- Simulated paper trades: 89 · no-trade (expired/unconfirmed): 176
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/89 = 43% vs break-even 46.0% (price paid + fee)
- Paper P&L after fees: -109.40 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 270
- Coinbase trade -> we received it: median 1027 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 134/265 | 131 | 0 | -59.52 |
| 10s | 129/265 | 136 | 0 | -76.05 |
| 20s | 116/265 | 149 | 0 | -55.65 |
| 30s | 89/265 | 176 | 0 | -109.40 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 140 · loops: 230945 · loops over 5s: 19 (0.01%)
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
