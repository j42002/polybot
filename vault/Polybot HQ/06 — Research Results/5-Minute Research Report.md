---
polybot_auto: true
updated: 2026-11-29 19:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 19:30 UTC | 5917 checkpoints logged | 5700 graded | 1198 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1150 settled rounds observed · 206 alerts (201 delivered) · **64 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 43/1122 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 65
2. **Model vs market accuracy (Brier, lower is better):** model 0.1595 vs market 0.1617 on 1150 rounds -> model sharper
3. **Simulated profit after fees:** -27.72 on 64 trades of $10 · win rate 45% vs break-even 48%, 95% range per trade -3.34 to +2.48
4. **Quote available at simulated tap (size not verified):** 5s 90/201 · 10s 88/201 · 20s 80/201 · 30s 64/201
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 108 runs, stalls over 5s 19/178147 loops, longest BTC price gap 21.8s · checks with no market quote 120/5645 (book fallback used 2267) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 64/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 64/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 119/201 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 64 tickets at every delay (right 29/64): 5s -57.83 · 10s -59.88 · 20s -47.41 · 30s -27.72. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 26, of which right 18/26. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1119 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1116 | 67.7% | 65.0% | +0.026 | -0.001 to +0.053 | $+292.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 1119 | 67.6% | 67.1% | +0.005 | -0.022 to +0.032 | $+56.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 593 | 49.7% | 42.7% | +0.070 | +0.034 to +0.107 | $+417.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 289 | 63.7% | 51.7% | +0.120 | +0.064 to +0.176 | $+346.51 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2058 vs market 0.2120 -> **model is sharper**

## 3:30 left (1143 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1137 | 65.5% | 63.6% | +0.019 | -0.006 to +0.045 | $+218.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 1142 | 71.0% | 71.3% | -0.003 | -0.028 to +0.023 | $-30.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 661 | 38.6% | 35.9% | +0.026 | -0.006 to +0.059 | $+175.02 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 134 | 55.2% | 51.6% | +0.037 | -0.047 to +0.120 | $+48.94 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1900 vs market 0.1905 -> **model is sharper**

## 3:00 left (1150 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1144 | 65.6% | 63.0% | +0.026 | +0.002 to +0.050 | $+298.27 | PASSES |
| Lean (bet the side BTC is on now) | 1145 | 75.1% | 74.5% | +0.006 | -0.018 to +0.030 | $+68.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 723 | 34.2% | 31.0% | +0.031 | +0.002 to +0.061 | $+226.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1691 vs market 0.1713 -> **model is sharper**

## 2:00 left (1152 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1092 | 60.3% | 58.4% | +0.020 | -0.002 to +0.041 | $+214.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 1070 | 81.6% | 80.1% | +0.015 | -0.007 to +0.037 | $+162.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 858 | 22.5% | 20.8% | +0.017 | -0.006 to +0.039 | $+143.55 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 33 | 87.9% | 74.1% | +0.137 | +0.025 to +0.249 | $+45.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1311 vs market 0.1295 -> **market is sharper**

## 1:00 left (1136 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 854 | 48.7% | 47.2% | +0.015 | -0.007 to +0.036 | $+125.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 717 | 84.5% | 81.2% | +0.033 | +0.008 to +0.059 | $+237.51 | PASSES |
| Edge (model beats the ask by 3c+) | 1001 | 14.4% | 11.5% | +0.029 | +0.012 to +0.045 | $+286.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0902 vs market 0.0953 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1198, bias $-0.03, sd $0.47 (set BASIS_SD near 0)
- spot at open: n=1197, bias $-5.11, sd $20.79 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1380 | 698 | 55% | 56% |
| 60%-70% | 1257 | 751 | 65% | 70% |
| 70%-80% | 1064 | 694 | 75% | 79% |
| 80%-90% | 1988 | 859 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1150 | 5520 | 0.1595 | 0.1617 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1198 (1150 with decision logging, v16+)
- Markets with a signal: 458
- Alerts attempted: 206 · delivered: 201 · delivery failed: 5
- Simulated fills (quote available, size not verified): 64
- Expired alerts: 137 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 182 markets, would have won 117, +72.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 97 markets, would have won 72, +210.76 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 182/201 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1187 · valid comparisons: 1122
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 38 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.15, typical gap $4.61, worst $21.03
- Coinbase would have named the wrong winner: 43/1122 (3.8%)
- Rounds settling within $10 of the target: 175, wrong winner 42 (24%)
- Rounds settling within $25 of the target: 436, wrong winner 43 (10%)
- Rounds settling within $50 of the target: 707, wrong winner 43 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 201 (goal: 300)
- Simulated paper trades: 64 · no-trade (expired/unconfirmed): 137
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 29/64 = 45% vs break-even 47.6% (price paid + fee)
- Paper P&L after fees: -27.72 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 206
- Coinbase trade -> we received it: median 1001 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 90/201 | 111 | 0 | +48.97 |
| 10s | 88/201 | 113 | 0 | +19.72 |
| 20s | 80/201 | 121 | 0 | +30.03 |
| 30s | 64/201 | 137 | 0 | -27.72 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 108 · loops: 178147 · loops over 5s: 19 (0.01%)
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
