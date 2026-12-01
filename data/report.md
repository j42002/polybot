# polybot report

Updated 2026-12-01 10:15 UTC | 8106 checkpoints logged | 7831 graded | 1648 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1600 settled rounds observed · 283 alerts (277 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1558 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 89
2. **Model vs market accuracy (Brier, lower is better):** model 0.1578 vs market 0.1599 on 1600 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 142/277 · 10s 136/277 · 20s 122/277 · 30s 94/277
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 150 runs, stalls over 5s 20/247439 loops, longest BTC price gap 21.8s · checks with no market quote 178/7834 (book fallback used 3204) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 161/277 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1524 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1521 | 67.9% | 65.5% | +0.024 | +0.001 to +0.047 | $+361.24 | PASSES |
| Lean (bet the side BTC is on now) | 1524 | 67.7% | 67.5% | +0.001 | -0.022 to +0.024 | $+17.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 837 | 47.6% | 41.4% | +0.062 | +0.031 to +0.092 | $+517.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 385 | 63.6% | 51.6% | +0.120 | +0.072 to +0.168 | $+462.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2100 -> **model is sharper**

## 3:30 left (1577 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1569 | 65.4% | 64.2% | +0.012 | -0.009 to +0.034 | $+194.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 1575 | 71.0% | 71.7% | -0.007 | -0.028 to +0.014 | $-110.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 939 | 38.3% | 34.8% | +0.035 | +0.007 to +0.062 | $+327.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 178 | 54.5% | 50.9% | +0.036 | -0.035 to +0.108 | $+64.28 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1871 vs market 0.1883 -> **model is sharper**

## 3:00 left (1582 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1570 | 66.5% | 63.0% | +0.035 | +0.015 to +0.055 | $+545.29 | PASSES |
| Lean (bet the side BTC is on now) | 1572 | 75.3% | 74.8% | +0.004 | -0.016 to +0.025 | $+66.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1019 | 33.6% | 30.4% | +0.031 | +0.007 to +0.056 | $+318.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 91 | 85.7% | 71.7% | +0.140 | +0.067 to +0.213 | $+127.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1666 vs market 0.1690 -> **model is sharper**

## 2:00 left (1586 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1483 | 60.4% | 58.5% | +0.019 | +0.000 to +0.037 | $+276.05 | PASSES |
| Lean (bet the side BTC is on now) | 1450 | 81.6% | 80.0% | +0.016 | -0.002 to +0.035 | $+235.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1192 | 22.1% | 20.6% | +0.015 | -0.003 to +0.034 | $+182.01 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 45 | 86.7% | 73.2% | +0.135 | +0.035 to +0.234 | $+60.54 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1285 -> **market is sharper**

## 1:00 left (1562 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1161 | 48.8% | 46.5% | +0.023 | +0.005 to +0.041 | $+269.46 | PASSES |
| Lean (bet the side BTC is on now) | 962 | 84.5% | 81.1% | +0.034 | +0.013 to +0.056 | $+329.11 | PASSES |
| Edge (model beats the ask by 3c+) | 1386 | 14.0% | 11.5% | +0.025 | +0.011 to +0.039 | $+346.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0892 vs market 0.0926 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1648, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1647, bias $-6.04, sd $22.24 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1852 | 942 | 55% | 55% |
| 60%-70% | 1714 | 1013 | 65% | 69% |
| 70%-80% | 1444 | 951 | 75% | 80% |
| 80%-90% | 2810 | 1210 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1600 | 7651 | 0.1578 | 0.1599 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1648 (1600 with decision logging, v16+)
- Markets with a signal: 621
- Alerts attempted: 283 · delivered: 277 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 183 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 245 markets, would have won 161, +138.49 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 130 markets, would have won 100, +307.97 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 15 markets, would have won 11, +18.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 246/277 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1647 · valid comparisons: 1558
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 53 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.19, typical gap $5.19, worst $23.86
- Coinbase would have named the wrong winner: 60/1558 (3.9%)
- Rounds settling within $10 of the target: 213, wrong winner 56 (26%)
- Rounds settling within $25 of the target: 546, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 916, wrong winner 60 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 277 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 183
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 283
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 142/277 | 135 | 0 | -48.88 |
| 10s | 136/277 | 141 | 0 | -54.92 |
| 20s | 122/277 | 155 | 0 | -49.39 |
| 30s | 94/277 | 183 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 150 · loops: 247439 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
