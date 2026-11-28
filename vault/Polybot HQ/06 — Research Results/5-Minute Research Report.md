---
polybot_auto: true
updated: 2026-11-28 19:35 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-28 19:31 UTC | 4553 checkpoints logged | 4351 graded | 919 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 871 settled rounds observed · 149 alerts (144 delivered) · **34 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 28/851 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 50
2. **Model vs market accuracy (Brier, lower is better):** model 0.1593 vs market 0.1625 on 871 rounds -> model sharper
3. **Simulated profit after fees:** +5.73 on 34 trades of $10 · win rate 50% vs break-even 49%, 95% range per trade -3.69 to +4.03
4. **Quote available at simulated tap (size not verified):** 5s 49/144 · 10s 47/144 · 20s 40/144 · 30s 34/144
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 82 runs, stalls over 5s 15/135255 loops, longest BTC price gap 21.8s · checks with no market quote 104/4281 (book fallback used 1745) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 34/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 34/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 89/144 delivered alerts (62%) vs average break-even 52% at the alert price.
- Same 34 tickets at every delay (right 17/34): 5s -0.53 · 10s -2.46 · 20s +2.63 · 30s +5.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (852 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 850 | 66.5% | 64.7% | +0.018 | -0.013 to +0.049 | $+154.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 852 | 66.5% | 66.9% | -0.004 | -0.035 to +0.027 | $-33.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 441 | 49.9% | 42.8% | +0.071 | +0.028 to +0.113 | $+311.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 209 | 64.6% | 52.1% | +0.125 | +0.059 to +0.190 | $+260.38 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2086 vs market 0.2145 -> **model is sharper**

## 3:30 left (868 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 864 | 66.9% | 63.5% | +0.034 | +0.005 to +0.063 | $+293.89 | PASSES |
| Lean (bet the side BTC is on now) | 868 | 70.4% | 71.0% | -0.006 | -0.036 to +0.023 | $-54.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 496 | 38.5% | 35.3% | +0.032 | -0.007 to +0.070 | $+156.75 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 104 | 57.7% | 52.0% | +0.057 | -0.036 to +0.149 | $+59.12 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1932 vs market 0.1946 -> **model is sharper**

## 3:00 left (876 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 874 | 65.9% | 62.1% | +0.038 | +0.011 to +0.065 | $+332.65 | PASSES |
| Lean (bet the side BTC is on now) | 875 | 75.4% | 74.2% | +0.012 | -0.015 to +0.040 | $+109.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 536 | 35.3% | 31.1% | +0.041 | +0.007 to +0.075 | $+221.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 48 | 89.6% | 71.8% | +0.178 | +0.088 to +0.267 | $+85.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1686 vs market 0.1731 -> **model is sharper**

## 2:00 left (883 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 839 | 61.3% | 58.8% | +0.024 | +0.000 to +0.048 | $+204.19 | PASSES |
| Lean (bet the side BTC is on now) | 824 | 82.6% | 79.9% | +0.027 | +0.003 to +0.052 | $+224.39 | PASSES |
| Edge (model beats the ask by 3c+) | 653 | 23.3% | 21.4% | +0.019 | -0.006 to +0.044 | $+123.31 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1261 -> **market is sharper**

## 1:00 left (872 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 654 | 49.4% | 48.1% | +0.013 | -0.012 to +0.038 | $+85.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 556 | 85.3% | 81.7% | +0.036 | +0.007 to +0.065 | $+200.25 | PASSES |
| Edge (model beats the ask by 3c+) | 770 | 15.6% | 12.2% | +0.034 | +0.015 to +0.053 | $+260.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0956 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=919, bias $-0.04, sd $0.54 (set BASIS_SD near 1)
- spot at open: n=919, bias $-4.22, sd $21.75 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1075 | 550 | 55% | 57% |
| 60%-70% | 978 | 589 | 65% | 69% |
| 70%-80% | 806 | 534 | 75% | 81% |
| 80%-90% | 1481 | 652 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 871 | 4171 | 0.1593 | 0.1625 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 919 (871 with decision logging, v16+)
- Markets with a signal: 343
- Alerts attempted: 149 · delivered: 144 · delivery failed: 5
- Simulated fills (quote available, size not verified): 34
- Expired alerts: 110 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 142 markets, would have won 96, +101.17 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 70 markets, would have won 52, +149.67 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 9 markets, would have won 6, +5.98 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 130/144 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 901 · valid comparisons: 851
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 30 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.18, typical gap $4.19, worst $20.80
- Coinbase would have named the wrong winner: 28/851 (3.3%)
- Rounds settling within $10 of the target: 131, wrong winner 27 (21%)
- Rounds settling within $25 of the target: 318, wrong winner 28 (9%)
- Rounds settling within $50 of the target: 509, wrong winner 28 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 144 (goal: 300)
- Simulated paper trades: 34 · no-trade (expired/unconfirmed): 110
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 17/34 = 50% vs break-even 49.2% (price paid + fee)
- Paper P&L after fees: +5.73 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 149
- Coinbase trade -> we received it: median 933 ms (worst 6396)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 27 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 49/144 | 95 | 0 | +80.58 |
| 10s | 47/144 | 97 | 0 | +51.45 |
| 20s | 40/144 | 104 | 0 | +43.86 |
| 30s | 34/144 | 110 | 0 | +5.73 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 82 · loops: 135255 · loops over 5s: 15 (0.01%)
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
