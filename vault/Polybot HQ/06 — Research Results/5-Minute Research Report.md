---
polybot_auto: true
updated: 2026-11-28 20:33 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-28 20:26 UTC | 4605 checkpoints logged | 4402 graded | 930 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 882 settled rounds observed · 154 alerts (149 delivered) · **36 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 28/862 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1591 vs market 0.1626 on 882 rounds -> model sharper
3. **Simulated profit after fees:** +28.52 on 36 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.95 to +4.54
4. **Quote available at simulated tap (size not verified):** 5s 51/149 · 10s 49/149 · 20s 42/149 · 30s 36/149
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 83 runs, stalls over 5s 15/136905 loops, longest BTC price gap 21.8s · checks with no market quote 104/4333 (book fallback used 1770) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 36/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 36/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 93/149 delivered alerts (62%) vs average break-even 52% at the alert price.
- Same 36 tickets at every delay (right 19/36): 5s +22.83 · 10s +20.90 · 20s +25.99 · 30s +28.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (863 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 861 | 66.6% | 64.6% | +0.020 | -0.011 to +0.050 | $+168.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 863 | 66.6% | 66.9% | -0.002 | -0.033 to +0.029 | $-19.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 447 | 50.3% | 42.9% | +0.074 | +0.032 to +0.116 | $+330.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 214 | 65.0% | 52.2% | +0.128 | +0.063 to +0.192 | $+273.64 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2084 vs market 0.2150 -> **model is sharper**

## 3:30 left (878 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 874 | 66.8% | 63.5% | +0.033 | +0.004 to +0.062 | $+292.04 | PASSES |
| Lean (bet the side BTC is on now) | 878 | 70.4% | 70.9% | -0.005 | -0.034 to +0.024 | $-45.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 501 | 38.7% | 35.5% | +0.032 | -0.006 to +0.070 | $+161.27 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 107 | 57.9% | 51.8% | +0.062 | -0.029 to +0.153 | $+66.23 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1928 vs market 0.1943 -> **model is sharper**

## 3:00 left (886 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 884 | 65.7% | 62.2% | +0.035 | +0.008 to +0.063 | $+312.95 | PASSES |
| Lean (bet the side BTC is on now) | 885 | 75.5% | 74.2% | +0.013 | -0.014 to +0.041 | $+117.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 542 | 35.6% | 31.1% | +0.045 | +0.011 to +0.078 | $+241.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 48 | 89.6% | 71.8% | +0.178 | +0.088 to +0.267 | $+85.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1683 vs market 0.1734 -> **model is sharper**

## 2:00 left (893 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 849 | 61.2% | 58.7% | +0.025 | +0.001 to +0.049 | $+212.74 | PASSES |
| Lean (bet the side BTC is on now) | 834 | 82.5% | 79.9% | +0.026 | +0.002 to +0.051 | $+220.28 | PASSES |
| Edge (model beats the ask by 3c+) | 659 | 23.2% | 21.4% | +0.018 | -0.007 to +0.044 | $+121.64 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1261 -> **market is sharper**

## 1:00 left (882 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 662 | 49.5% | 48.3% | +0.013 | -0.012 to +0.037 | $+84.64 | NO EDGE |
| Lean (bet the side BTC is on now) | 563 | 85.3% | 81.7% | +0.036 | +0.007 to +0.064 | $+201.12 | PASSES |
| Edge (model beats the ask by 3c+) | 778 | 15.6% | 12.2% | +0.034 | +0.015 to +0.053 | $+264.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0888 vs market 0.0960 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=930, bias $-0.04, sd $0.53 (set BASIS_SD near 1)
- spot at open: n=930, bias $-4.18, sd $21.63 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1090 | 557 | 55% | 56% |
| 60%-70% | 989 | 596 | 65% | 69% |
| 70%-80% | 821 | 541 | 75% | 81% |
| 80%-90% | 1491 | 659 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 882 | 4222 | 0.1591 | 0.1626 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 930 (882 with decision logging, v16+)
- Markets with a signal: 351
- Alerts attempted: 154 · delivered: 149 · delivery failed: 5
- Simulated fills (quote available, size not verified): 36
- Expired alerts: 113 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 142 markets, would have won 96, +101.17 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 72 markets, would have won 54, +160.71 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 9 markets, would have won 6, +5.98 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 135/149 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 912 · valid comparisons: 862
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 30 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.16, typical gap $4.18, worst $20.80
- Coinbase would have named the wrong winner: 28/862 (3.2%)
- Rounds settling within $10 of the target: 136, wrong winner 27 (20%)
- Rounds settling within $25 of the target: 327, wrong winner 28 (9%)
- Rounds settling within $50 of the target: 520, wrong winner 28 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 149 (goal: 300)
- Simulated paper trades: 36 · no-trade (expired/unconfirmed): 113
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 19/36 = 53% vs break-even 49.2% (price paid + fee)
- Paper P&L after fees: +28.52 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 154
- Coinbase trade -> we received it: median 992 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 27 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1556 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 51/149 | 98 | 0 | +103.94 |
| 10s | 49/149 | 100 | 0 | +74.81 |
| 20s | 42/149 | 107 | 0 | +67.22 |
| 30s | 36/149 | 113 | 0 | +28.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 83 · loops: 136905 · loops over 5s: 15 (0.01%)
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
