---
polybot_auto: true
updated: 2026-12-14 05:53 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-14 05:39 UTC | 24816 checkpoints logged | 23525 graded | 5041 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4993 settled rounds observed · 731 alerts (717 delivered) · **191 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 115/4776 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 443
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 4993 rounds -> model sharper
3. **Simulated profit after fees:** -115.65 on 191 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.28 to +1.07
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 191 trades at the live 0.11 coefficient -132.04 · zero fee -11.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 342/717 · 10s 315/717 · 20s 270/717 · 30s 191/717
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 475 runs, stalls over 5s 47/783619 loops, longest BTC price gap 21.8s · checks with no market quote 1179/24544 (book fallback used 9134) · bad close samples 99 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 191/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 191/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 437/716 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 191 tickets at every delay (right 85/191): 5s -171.83 · 10s -177.98 · 20s -171.57 · 30s -115.65. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 151, of which right 102/151. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4452 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4412 | 65.8% | 65.4% | +0.004 | -0.010 to +0.017 | $+171.42 | NO EDGE |
| Lean (bet the side BTC is on now) | 4415 | 67.8% | 67.7% | +0.001 | -0.012 to +0.015 | $+47.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2214 | 45.0% | 38.2% | +0.068 | +0.050 to +0.087 | $+1510.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 862 | 63.3% | 50.6% | +0.128 | +0.096 to +0.159 | $+1099.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2111 -> **model is sharper**

## 3:30 left (4713 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4661 | 66.3% | 64.3% | +0.020 | +0.007 to +0.032 | $+911.41 | PASSES |
| Lean (bet the side BTC is on now) | 4667 | 72.6% | 71.8% | +0.008 | -0.004 to +0.021 | $+378.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2688 | 38.1% | 33.0% | +0.051 | +0.035 to +0.067 | $+1371.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 527 | 63.0% | 51.5% | +0.115 | +0.075 to +0.155 | $+605.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1884 -> **model is sharper**

## 3:00 left (4768 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4691 | 66.4% | 63.4% | +0.030 | +0.018 to +0.042 | $+1405.83 | PASSES |
| Lean (bet the side BTC is on now) | 4698 | 75.7% | 75.1% | +0.006 | -0.006 to +0.018 | $+277.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3005 | 32.6% | 28.3% | +0.043 | +0.029 to +0.058 | $+1305.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 179 | 84.4% | 72.1% | +0.122 | +0.069 to +0.176 | $+219.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1689 -> **model is sharper**

## 2:00 left (4816 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4483 | 61.6% | 59.4% | +0.022 | +0.012 to +0.033 | $+1003.77 | PASSES |
| Lean (bet the side BTC is on now) | 4407 | 82.8% | 80.2% | +0.026 | +0.015 to +0.036 | $+1127.53 | PASSES |
| Edge (model beats the ask by 3c+) | 3594 | 21.1% | 19.5% | +0.015 | +0.005 to +0.026 | $+556.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 125 | 92.0% | 73.0% | +0.190 | +0.141 to +0.238 | $+236.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1264 -> **market is sharper**

## 1:00 left (4776 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3551 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1054.17 | PASSES |
| Lean (bet the side BTC is on now) | 2938 | 86.9% | 81.6% | +0.053 | +0.041 to +0.065 | $+1552.03 | PASSES |
| Edge (model beats the ask by 3c+) | 4200 | 14.5% | 11.7% | +0.028 | +0.021 to +0.036 | $+1192.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5007, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5006, bias $-3.04, sd $33.43 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5793 | 2948 | 55% | 57% |
| 60%-70% | 5261 | 3181 | 65% | 71% |
| 70%-80% | 4217 | 2837 | 75% | 83% |
| 80%-90% | 8243 | 3758 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4993 | 23345 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5041 (4993 with decision logging, v16+)
- Markets with a signal: 1539
- Alerts attempted: 731 · delivered: 717 · delivery failed: 14
- Simulated fills (quote available, size not verified): 191
- Expired alerts: 526 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 612 markets, would have won 417, +546.60 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 274 markets, would have won 220, +758.12 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 666/717 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5219 · valid comparisons: 4776
- Missing/untrusted: 99 sampling gaps (>6s hole or <20 samples), 306 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.04, typical gap $7.70, worst $359.05
- Coinbase would have named the wrong winner: 115/4776 (2.4%)
- Rounds settling within $10 of the target: 534, wrong winner 109 (20%)
- Rounds settling within $25 of the target: 1331, wrong winner 115 (9%)
- Rounds settling within $50 of the target: 2347, wrong winner 115 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 716 (goal: 300)
- Simulated paper trades: 191 · no-trade (expired/unconfirmed): 525
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/191 = 45% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -115.65 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 731
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 342/716 | 374 | 0 | +410.22 |
| 10s | 315/716 | 401 | 0 | +382.83 |
| 20s | 270/716 | 446 | 0 | +163.46 |
| 30s | 191/716 | 525 | 0 | -115.65 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 475 · loops: 783619 · loops over 5s: 47 (0.01%)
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
