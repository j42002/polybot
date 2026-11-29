---
polybot_auto: true
updated: 2026-11-29 08:39 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 08:25 UTC | 5287 checkpoints logged | 5080 graded | 1070 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1022 settled rounds observed · 184 alerts (179 delivered) · **54 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 40/997 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 58
2. **Model vs market accuracy (Brier, lower is better):** model 0.1586 vs market 0.1614 on 1022 rounds -> model sharper
3. **Simulated profit after fees:** -26.32 on 54 trades of $10 · win rate 46% vs break-even 48%, 95% range per trade -3.57 to +2.59
4. **Quote available at simulated tap (size not verified):** 5s 74/179 · 10s 72/179 · 20s 65/179 · 30s 54/179
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 96 runs, stalls over 5s 18/158349 loops, longest BTC price gap 21.8s · checks with no market quote 110/5015 (book fallback used 2035) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 54/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 54/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 109/179 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 54 tickets at every delay (right 25/54): 5s -34.35 · 10s -36.51 · 20s -24.04 · 30s -26.32. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 20, of which right 15/20. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (998 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 995 | 67.2% | 64.9% | +0.023 | -0.005 to +0.052 | $+233.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 998 | 67.3% | 67.0% | +0.004 | -0.025 to +0.032 | $+35.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 529 | 51.0% | 43.0% | +0.080 | +0.041 to +0.119 | $+423.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 255 | 65.1% | 52.2% | +0.129 | +0.070 to +0.188 | $+329.30 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2066 vs market 0.2145 -> **model is sharper**

## 3:30 left (1017 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1012 | 66.5% | 63.5% | +0.030 | +0.003 to +0.056 | $+298.75 | PASSES |
| Lean (bet the side BTC is on now) | 1017 | 70.9% | 71.1% | -0.002 | -0.029 to +0.025 | $-23.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 588 | 38.4% | 36.0% | +0.025 | -0.011 to +0.060 | $+144.83 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 125 | 55.2% | 51.8% | +0.034 | -0.052 to +0.119 | $+42.23 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1910 vs market 0.1915 -> **model is sharper**

## 3:00 left (1023 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1020 | 65.5% | 62.6% | +0.029 | +0.004 to +0.054 | $+297.54 | PASSES |
| Lean (bet the side BTC is on now) | 1021 | 75.5% | 74.3% | +0.012 | -0.013 to +0.038 | $+125.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 639 | 34.6% | 31.4% | +0.031 | +0.000 to +0.063 | $+201.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 58 | 84.5% | 71.9% | +0.126 | +0.032 to +0.220 | $+73.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1687 vs market 0.1710 -> **model is sharper**

## 2:00 left (1028 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 975 | 61.2% | 58.8% | +0.024 | +0.002 to +0.047 | $+236.31 | PASSES |
| Lean (bet the side BTC is on now) | 958 | 82.4% | 80.1% | +0.022 | -0.000 to +0.045 | $+214.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 764 | 22.8% | 20.8% | +0.019 | -0.004 to +0.043 | $+148.17 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 30 | 90.0% | 73.9% | +0.161 | +0.052 to +0.270 | $+48.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1261 -> **market is sharper**

## 1:00 left (1014 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 765 | 48.4% | 47.2% | +0.012 | -0.010 to +0.035 | $+92.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 643 | 85.2% | 81.3% | +0.039 | +0.013 to +0.066 | $+253.03 | PASSES |
| Edge (model beats the ask by 3c+) | 896 | 15.0% | 11.8% | +0.032 | +0.014 to +0.049 | $+282.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0881 vs market 0.0946 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1070, bias $-0.03, sd $0.50 (set BASIS_SD near 0)
- spot at open: n=1069, bias $-4.72, sd $20.56 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1233 | 625 | 55% | 57% |
| 60%-70% | 1122 | 671 | 65% | 70% |
| 70%-80% | 956 | 621 | 75% | 79% |
| 80%-90% | 1758 | 763 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1022 | 4900 | 0.1586 | 0.1614 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1070 (1022 with decision logging, v16+)
- Markets with a signal: 414
- Alerts attempted: 184 · delivered: 179 · delivery failed: 5
- Simulated fills (quote available, size not verified): 54
- Expired alerts: 125 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 163 markets, would have won 107, +76.29 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 89 markets, would have won 66, +191.27 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 164/179 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1055 · valid comparisons: 997
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 34 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.73, typical gap $4.50, worst $21.03
- Coinbase would have named the wrong winner: 40/997 (4.0%)
- Rounds settling within $10 of the target: 164, wrong winner 39 (24%)
- Rounds settling within $25 of the target: 395, wrong winner 40 (10%)
- Rounds settling within $50 of the target: 635, wrong winner 40 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 179 (goal: 300)
- Simulated paper trades: 54 · no-trade (expired/unconfirmed): 125
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 25/54 = 46% vs break-even 48.5% (price paid + fee)
- Paper P&L after fees: -26.32 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 184
- Coinbase trade -> we received it: median 1027 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 69 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 74/179 | 105 | 0 | +70.12 |
| 10s | 72/179 | 107 | 0 | +40.76 |
| 20s | 65/179 | 114 | 0 | +40.55 |
| 30s | 54/179 | 125 | 0 | -26.32 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 96 · loops: 158349 · loops over 5s: 18 (0.01%)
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
