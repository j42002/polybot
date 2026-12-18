---
polybot_auto: true
updated: 2026-12-18 11:13 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-18 11:12 UTC | 30143 checkpoints logged | 28371 graded | 6132 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6084 settled rounds observed · 829 alerts (813 delivered) · **213 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5809 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 586
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 6084 rounds -> model sharper
3. **Simulated profit after fees:** -177.00 on 213 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 213 trades at the live 0.11 coefficient -195.34 · zero fee -60.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 405/813 · 10s 365/813 · 20s 307/813 · 30s 213/813
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 582 runs, stalls over 5s 57/960145 loops, longest BTC price gap 21.8s · checks with no market quote 1660/29871 (book fallback used 10966) · bad close samples 123 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 213/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 213/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 501/812 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 213 tickets at every delay (right 92/213): 5s -246.42 · 10s -252.59 · 20s -246.13 · 30s -177.00. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 192, of which right 134/192. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5348 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5308 | 65.9% | 65.7% | +0.002 | -0.010 to +0.015 | $+127.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 5311 | 68.0% | 67.9% | +0.001 | -0.011 to +0.013 | $+52.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2616 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1651.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 995 | 63.6% | 50.6% | +0.130 | +0.101 to +0.160 | $+1295.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2094 -> **model is sharper**

## 3:30 left (5635 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5582 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+736.13 | PASSES |
| Lean (bet the side BTC is on now) | 5588 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+304.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3193 | 37.0% | 32.4% | +0.045 | +0.031 to +0.060 | $+1452.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 600 | 63.0% | 51.1% | +0.119 | +0.082 to +0.157 | $+716.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1882 -> **model is sharper**

## 3:00 left (5709 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5628 | 66.2% | 63.7% | +0.026 | +0.015 to +0.036 | $+1454.04 | PASSES |
| Lean (bet the side BTC is on now) | 5636 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+255.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3577 | 31.8% | 27.8% | +0.040 | +0.027 to +0.052 | $+1414.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 207 | 84.5% | 72.3% | +0.122 | +0.073 to +0.172 | $+253.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1685 -> **model is sharper**

## 2:00 left (5868 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5476 | 61.9% | 59.6% | +0.023 | +0.013 to +0.033 | $+1259.98 | PASSES |
| Lean (bet the side BTC is on now) | 5389 | 82.4% | 80.3% | +0.021 | +0.012 to +0.031 | $+1151.69 | PASSES |
| Edge (model beats the ask by 3c+) | 4396 | 21.4% | 19.3% | +0.021 | +0.011 to +0.030 | $+904.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 157 | 91.7% | 72.8% | +0.189 | +0.145 to +0.233 | $+296.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1287 -> **model is sharper**

## 1:00 left (5811 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4330 | 49.3% | 46.4% | +0.029 | +0.020 to +0.038 | $+1246.40 | PASSES |
| Lean (bet the side BTC is on now) | 3591 | 86.7% | 81.9% | +0.049 | +0.038 to +0.060 | $+1745.29 | PASSES |
| Edge (model beats the ask by 3c+) | 5115 | 14.8% | 11.8% | +0.031 | +0.024 to +0.038 | $+1564.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0817 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6098, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6097, bias $-2.61, sd $31.85 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6893 | 3526 | 55% | 57% |
| 60%-70% | 6380 | 3853 | 65% | 70% |
| 70%-80% | 5073 | 3430 | 75% | 83% |
| 80%-90% | 10014 | 4573 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6084 | 28191 | 0.1544 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6132 (6084 with decision logging, v16+)
- Markets with a signal: 1788
- Alerts attempted: 829 · delivered: 813 · delivery failed: 16
- Simulated fills (quote available, size not verified): 213
- Expired alerts: 600 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 737 markets, would have won 505, +692.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 310 markets, would have won 249, +849.48 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 762/813 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6395 · valid comparisons: 5809
- Missing/untrusted: 123 sampling gaps (>6s hole or <20 samples), 425 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.70, typical gap $7.14, worst $359.05
- Coinbase would have named the wrong winner: 127/5809 (2.2%)
- Rounds settling within $10 of the target: 655, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1604, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2844, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 812 (goal: 300)
- Simulated paper trades: 213 · no-trade (expired/unconfirmed): 599
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/213 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -177.00 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 829
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 405/812 | 407 | 0 | +584.45 |
| 10s | 365/812 | 447 | 0 | +476.62 |
| 20s | 307/812 | 505 | 0 | +185.12 |
| 30s | 213/812 | 599 | 0 | -177.00 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 582 · loops: 960145 · loops over 5s: 57 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
