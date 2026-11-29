---
polybot_auto: true
updated: 2026-11-29 12:33 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 12:08 UTC | 5497 checkpoints logged | 5292 graded | 1114 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1066 settled rounds observed · 195 alerts (190 delivered) · **60 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 42/1041 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 58
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1607 on 1066 rounds -> model sharper
3. **Simulated profit after fees:** -10.74 on 60 trades of $10 · win rate 47% vs break-even 47%, 95% range per trade -3.19 to +2.83
4. **Quote available at simulated tap (size not verified):** 5s 83/190 · 10s 81/190 · 20s 74/190 · 30s 60/190
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 100 runs, stalls over 5s 18/164948 loops, longest BTC price gap 21.8s · checks with no market quote 110/5225 (book fallback used 2127) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 60/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 60/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 116/190 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 60 tickets at every delay (right 28/60): 5s -38.61 · 10s -40.77 · 20s -28.30 · 30s -10.74. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1042 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1039 | 67.9% | 64.9% | +0.029 | +0.002 to +0.057 | $+306.02 | PASSES |
| Lean (bet the side BTC is on now) | 1042 | 68.0% | 67.0% | +0.011 | -0.017 to +0.039 | $+111.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 557 | 51.2% | 43.1% | +0.080 | +0.043 to +0.118 | $+447.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 272 | 65.1% | 51.9% | +0.132 | +0.075 to +0.189 | $+358.91 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2123 -> **model is sharper**

## 3:30 left (1060 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1055 | 66.1% | 63.5% | +0.026 | -0.000 to +0.052 | $+275.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 1060 | 71.2% | 71.1% | +0.001 | -0.025 to +0.027 | $+9.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 613 | 38.5% | 36.1% | +0.024 | -0.010 to +0.058 | $+146.72 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 127 | 55.1% | 51.7% | +0.034 | -0.050 to +0.119 | $+43.67 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1897 vs market 0.1900 -> **model is sharper**

## 3:00 left (1066 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1062 | 65.3% | 62.7% | +0.027 | +0.002 to +0.051 | $+284.41 | PASSES |
| Lean (bet the side BTC is on now) | 1063 | 75.6% | 74.3% | +0.014 | -0.011 to +0.038 | $+143.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 671 | 34.4% | 31.5% | +0.029 | -0.001 to +0.060 | $+196.49 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 62 | 83.9% | 71.9% | +0.120 | +0.027 to +0.212 | $+74.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1681 vs market 0.1703 -> **model is sharper**

## 2:00 left (1069 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1015 | 60.9% | 58.6% | +0.023 | +0.001 to +0.045 | $+230.08 | PASSES |
| Lean (bet the side BTC is on now) | 996 | 82.2% | 80.0% | +0.022 | -0.000 to +0.044 | $+218.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 795 | 22.6% | 20.8% | +0.018 | -0.005 to +0.041 | $+144.41 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 31 | 90.3% | 74.0% | +0.163 | +0.058 to +0.269 | $+50.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1264 -> **market is sharper**

## 1:00 left (1055 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 798 | 48.4% | 47.2% | +0.011 | -0.011 to +0.034 | $+90.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 670 | 85.1% | 81.3% | +0.037 | +0.011 to +0.064 | $+250.14 | PASSES |
| Edge (model beats the ask by 3c+) | 931 | 14.9% | 11.7% | +0.032 | +0.015 to +0.049 | $+296.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0885 vs market 0.0954 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1114, bias $-0.03, sd $0.49 (set BASIS_SD near 0)
- spot at open: n=1113, bias $-5.01, sd $20.59 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1282 | 649 | 55% | 57% |
| 60%-70% | 1172 | 699 | 65% | 70% |
| 70%-80% | 996 | 646 | 75% | 80% |
| 80%-90% | 1831 | 792 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1066 | 5112 | 0.1579 | 0.1607 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1114 (1066 with decision logging, v16+)
- Markets with a signal: 434
- Alerts attempted: 195 · delivered: 190 · delivery failed: 5
- Simulated fills (quote available, size not verified): 60
- Expired alerts: 130 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 170 markets, would have won 111, +78.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 93 markets, would have won 69, +201.07 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 172/190 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1099 · valid comparisons: 1041
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 34 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.94, typical gap $4.59, worst $21.03
- Coinbase would have named the wrong winner: 42/1041 (4.0%)
- Rounds settling within $10 of the target: 169, wrong winner 41 (24%)
- Rounds settling within $25 of the target: 409, wrong winner 42 (10%)
- Rounds settling within $50 of the target: 663, wrong winner 42 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 190 (goal: 300)
- Simulated paper trades: 60 · no-trade (expired/unconfirmed): 130
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 28/60 = 47% vs break-even 47.4% (price paid + fee)
- Paper P&L after fees: -10.74 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 195
- Coinbase trade -> we received it: median 1011 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 83/190 | 107 | 0 | +74.79 |
| 10s | 81/190 | 109 | 0 | +45.43 |
| 20s | 74/190 | 116 | 0 | +45.22 |
| 30s | 60/190 | 130 | 0 | -10.74 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 100 · loops: 164948 · loops over 5s: 18 (0.01%)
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
