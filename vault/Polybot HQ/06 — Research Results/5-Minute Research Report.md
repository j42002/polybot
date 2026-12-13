---
polybot_auto: true
updated: 2026-12-13 00:21 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-13 00:14 UTC | 23200 checkpoints logged | 21995 graded | 4714 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4666 settled rounds observed · 693 alerts (682 delivered) · **178 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 108/4463 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 415
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1584 on 4666 rounds -> model sharper
3. **Simulated profit after fees:** -128.90 on 178 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.46 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 178 trades at the live 0.11 coefficient -144.17 · zero fee -32.35. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 314/682 · 10s 290/682 · 20s 247/682 · 30s 178/682
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 444 runs, stalls over 5s 41/732486 loops, longest BTC price gap 21.8s · checks with no market quote 1093/22928 (book fallback used 8534) · bad close samples 92 · undelivered alerts 11 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 178/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 178/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 417/681 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 178 tickets at every delay (right 78/178): 5s -177.67 · 10s -183.80 · 20s -175.40 · 30s -128.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 136, of which right 92/136. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4154 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4114 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+122.18 | NO EDGE |
| Lean (bet the side BTC is on now) | 4117 | 67.7% | 67.7% | +0.000 | -0.014 to +0.014 | $+2.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2081 | 45.1% | 38.1% | +0.070 | +0.051 to +0.090 | $+1463.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 817 | 63.3% | 50.5% | +0.128 | +0.095 to +0.160 | $+1042.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2115 -> **model is sharper**

## 3:30 left (4409 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4357 | 66.4% | 64.3% | +0.020 | +0.007 to +0.033 | $+883.49 | PASSES |
| Lean (bet the side BTC is on now) | 4363 | 72.5% | 71.8% | +0.007 | -0.006 to +0.020 | $+306.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2520 | 38.1% | 32.9% | +0.052 | +0.035 to +0.068 | $+1307.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 494 | 63.0% | 51.5% | +0.114 | +0.073 to +0.155 | $+563.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1885 -> **model is sharper**

## 3:00 left (4459 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4384 | 66.6% | 63.5% | +0.032 | +0.020 to +0.044 | $+1385.66 | PASSES |
| Lean (bet the side BTC is on now) | 4390 | 75.7% | 75.3% | +0.004 | -0.008 to +0.017 | $+192.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2818 | 32.5% | 28.2% | +0.043 | +0.029 to +0.058 | $+1219.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 85.9% | 72.1% | +0.138 | +0.085 to +0.191 | $+234.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1685 -> **model is sharper**

## 2:00 left (4507 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4181 | 61.7% | 59.4% | +0.022 | +0.012 to +0.033 | $+940.17 | PASSES |
| Lean (bet the side BTC is on now) | 4107 | 82.6% | 80.2% | +0.024 | +0.013 to +0.035 | $+971.94 | PASSES |
| Edge (model beats the ask by 3c+) | 3367 | 21.1% | 19.4% | +0.017 | +0.006 to +0.028 | $+567.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 113 | 91.2% | 73.2% | +0.180 | +0.127 to +0.233 | $+203.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1269 vs market 0.1267 -> **market is sharper**

## 1:00 left (4466 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3306 | 49.4% | 46.2% | +0.031 | +0.021 to +0.042 | $+1031.38 | PASSES |
| Lean (bet the side BTC is on now) | 2722 | 87.1% | 81.5% | +0.055 | +0.043 to +0.068 | $+1506.81 | PASSES |
| Edge (model beats the ask by 3c+) | 3932 | 14.6% | 11.8% | +0.028 | +0.021 to +0.036 | $+1117.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0805 vs market 0.0877 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4680, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4679, bias $-3.35, sd $34.35 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5385 | 2745 | 55% | 57% |
| 60%-70% | 4902 | 2962 | 65% | 70% |
| 70%-80% | 3941 | 2656 | 75% | 83% |
| 80%-90% | 7756 | 3522 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4666 | 21815 | 0.1543 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4714 (4666 with decision logging, v16+)
- Markets with a signal: 1450
- Alerts attempted: 693 · delivered: 682 · delivery failed: 11
- Simulated fills (quote available, size not verified): 178
- Expired alerts: 504 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 576 markets, would have won 392, +515.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 255 markets, would have won 205, +712.08 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 633/682 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4878 · valid comparisons: 4463
- Missing/untrusted: 92 sampling gaps (>6s hole or <20 samples), 285 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.37, typical gap $7.83, worst $359.05
- Coinbase would have named the wrong winner: 108/4463 (2.4%)
- Rounds settling within $10 of the target: 483, wrong winner 102 (21%)
- Rounds settling within $25 of the target: 1195, wrong winner 108 (9%)
- Rounds settling within $50 of the target: 2118, wrong winner 108 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 681 (goal: 300)
- Simulated paper trades: 178 · no-trade (expired/unconfirmed): 503
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 78/178 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -128.90 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 693
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 314/681 | 367 | 0 | +334.19 |
| 10s | 290/681 | 391 | 0 | +315.92 |
| 20s | 247/681 | 434 | 0 | +77.70 |
| 30s | 178/681 | 503 | 0 | -128.90 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 444 · loops: 732486 · loops over 5s: 41 (0.01%)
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
