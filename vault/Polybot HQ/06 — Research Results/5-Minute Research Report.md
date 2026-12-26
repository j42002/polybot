---
polybot_auto: true
updated: 2026-12-26 01:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-26 01:27 UTC | 39899 checkpoints logged | 36498 graded | 8111 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8063 settled rounds observed · 1105 alerts (1079 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 159/7695 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 799
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 8063 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 539/1079 · 10s 470/1079 · 20s 373/1079 · 30s 273/1079
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 773 runs, stalls over 5s 82/1275220 loops, longest BTC price gap 1162.7s · checks with no market quote 3288/39627 (book fallback used 13873) · bad close samples 175 · undelivered alerts 26 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 665/1078 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 266, of which right 181/266. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6688 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6642 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+461.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 6651 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+268.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3286 | 45.3% | 38.6% | +0.066 | +0.051 to +0.082 | $+2181.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1307 | 64.0% | 50.8% | +0.132 | +0.107 to +0.158 | $+1725.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2099 -> **model is sharper**

## 3:30 left (7085 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7024 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1195.67 | PASSES |
| Lean (bet the side BTC is on now) | 7037 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+583.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4008 | 38.3% | 33.2% | +0.051 | +0.038 to +0.064 | $+2051.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 790 | 63.3% | 50.8% | +0.124 | +0.092 to +0.157 | $+983.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1886 -> **model is sharper**

## 3:00 left (7247 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7154 | 66.2% | 63.5% | +0.026 | +0.017 to +0.036 | $+1876.36 | PASSES |
| Lean (bet the side BTC is on now) | 7170 | 75.7% | 75.0% | +0.007 | -0.003 to +0.016 | $+479.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4475 | 32.2% | 28.3% | +0.039 | +0.028 to +0.051 | $+1751.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 85.7% | 72.2% | +0.135 | +0.092 to +0.178 | $+350.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1685 -> **model is sharper**

## 2:00 left (7779 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7298 | 62.1% | 59.4% | +0.026 | +0.018 to +0.034 | $+1908.80 | PASSES |
| Lean (bet the side BTC is on now) | 7195 | 82.1% | 79.8% | +0.022 | +0.014 to +0.031 | $+1602.07 | PASSES |
| Edge (model beats the ask by 3c+) | 5800 | 22.2% | 20.0% | +0.022 | +0.013 to +0.031 | $+1273.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 222 | 91.0% | 72.3% | +0.187 | +0.149 to +0.225 | $+415.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7699 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5808 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1760.68 | PASSES |
| Lean (bet the side BTC is on now) | 4855 | 86.8% | 81.8% | +0.051 | +0.041 to +0.060 | $+2460.14 | PASSES |
| Edge (model beats the ask by 3c+) | 6770 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+1921.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8077, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8075, bias $-1.46, sd $33.26 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8938 | 4571 | 55% | 57% |
| 60%-70% | 8114 | 4960 | 65% | 71% |
| 70%-80% | 6453 | 4411 | 75% | 83% |
| 80%-90% | 12982 | 5997 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8063 | 36318 | 0.1537 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8111 (8063 with decision logging, v16+)
- Markets with a signal: 2364
- Alerts attempted: 1105 · delivered: 1079 · delivery failed: 26
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 806 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 942 markets, would have won 650, +910.09 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 418 markets, would have won 336, +1147.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1024/1079 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8494 · valid comparisons: 7695
- Missing/untrusted: 175 sampling gaps (>6s hole or <20 samples), 586 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.42, worst $559.71
- Coinbase would have named the wrong winner: 159/7695 (2.1%)
- Rounds settling within $10 of the target: 914, wrong winner 148 (16%)
- Rounds settling within $25 of the target: 2272, wrong winner 155 (7%)
- Rounds settling within $50 of the target: 3969, wrong winner 155 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1078 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 805
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1105
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 539/1078 | 539 | 0 | +637.69 |
| 10s | 470/1078 | 608 | 0 | +462.89 |
| 20s | 373/1078 | 705 | 0 | +18.68 |
| 30s | 273/1078 | 805 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 773 · loops: 1275220 · loops over 5s: 82 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
