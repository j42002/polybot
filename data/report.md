# polybot report

Updated 2026-12-01 21:20 UTC | 8731 checkpoints logged | 8445 graded | 1777 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1729 settled rounds observed · 300 alerts (294 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1683 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 95
2. **Model vs market accuracy (Brier, lower is better):** model 0.1572 vs market 0.1594 on 1729 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 148/294 · 10s 140/294 · 20s 126/294 · 30s 97/294
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 162 runs, stalls over 5s 20/267237 loops, longest BTC price gap 21.8s · checks with no market quote 189/8459 (book fallback used 3484) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 173/294 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 51, of which right 31/51. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1641 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1638 | 67.4% | 65.6% | +0.018 | -0.004 to +0.040 | $+292.44 | NO EDGE |
| Lean (bet the side BTC is on now) | 1641 | 67.5% | 67.7% | -0.002 | -0.024 to +0.020 | $-33.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 895 | 46.6% | 40.9% | +0.057 | +0.028 to +0.086 | $+511.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 402 | 63.2% | 51.7% | +0.115 | +0.068 to +0.162 | $+463.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2097 -> **model is sharper**

## 3:30 left (1704 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1696 | 65.2% | 64.2% | +0.009 | -0.011 to +0.030 | $+157.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 1702 | 71.6% | 71.9% | -0.003 | -0.024 to +0.018 | $-51.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1011 | 37.7% | 34.6% | +0.031 | +0.005 to +0.058 | $+314.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 190 | 55.8% | 50.8% | +0.050 | -0.019 to +0.119 | $+94.45 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1864 vs market 0.1874 -> **model is sharper**

## 3:00 left (1708 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1695 | 67.2% | 63.4% | +0.038 | +0.019 to +0.057 | $+645.63 | PASSES |
| Lean (bet the side BTC is on now) | 1697 | 75.4% | 75.1% | +0.003 | -0.017 to +0.022 | $+49.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1096 | 33.2% | 30.0% | +0.032 | +0.009 to +0.055 | $+352.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 86.3% | 72.0% | +0.144 | +0.074 to +0.213 | $+136.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1675 -> **model is sharper**

## 2:00 left (1709 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1598 | 60.2% | 58.6% | +0.016 | -0.002 to +0.034 | $+256.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 1563 | 81.4% | 80.2% | +0.013 | -0.005 to +0.031 | $+200.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1285 | 21.7% | 20.2% | +0.015 | -0.003 to +0.033 | $+196.77 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 47 | 87.2% | 72.6% | +0.146 | +0.049 to +0.243 | $+68.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1285 -> **market is sharper**

## 1:00 left (1683 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1253 | 48.8% | 46.1% | +0.027 | +0.009 to +0.044 | $+332.96 | PASSES |
| Lean (bet the side BTC is on now) | 1036 | 84.8% | 81.3% | +0.036 | +0.015 to +0.057 | $+371.27 | PASSES |
| Edge (model beats the ask by 3c+) | 1498 | 14.2% | 11.4% | +0.027 | +0.014 to +0.040 | $+409.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0879 vs market 0.0924 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1777, bias $-0.02, sd $0.39 (set BASIS_SD near 0)
- spot at open: n=1776, bias $-6.03, sd $22.29 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1990 | 1010 | 55% | 56% |
| 60%-70% | 1841 | 1095 | 65% | 69% |
| 70%-80% | 1551 | 1021 | 75% | 80% |
| 80%-90% | 3052 | 1310 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1729 | 8265 | 0.1572 | 0.1594 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1777 (1729 with decision logging, v16+)
- Markets with a signal: 653
- Alerts attempted: 300 · delivered: 294 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 197 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 253 markets, would have won 166, +136.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 137 markets, would have won 106, +333.25 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 261/294 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1778 · valid comparisons: 1683
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 57 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.09, typical gap $5.11, worst $23.86
- Coinbase would have named the wrong winner: 64/1683 (3.8%)
- Rounds settling within $10 of the target: 230, wrong winner 60 (26%)
- Rounds settling within $25 of the target: 579, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 976, wrong winner 64 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 294 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 197
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 300
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1553 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 148/294 | 146 | 0 | -42.45 |
| 10s | 140/294 | 154 | 0 | -69.81 |
| 20s | 126/294 | 168 | 0 | -64.98 |
| 30s | 97/294 | 197 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 162 · loops: 267237 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
