---
polybot_auto: true
updated: 2026-12-16 11:55 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-16 11:45 UTC | 27695 checkpoints logged | 26383 graded | 5634 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5586 settled rounds observed · 781 alerts (765 delivered) · **201 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5336 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 510
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1580 on 5586 rounds -> model sharper
3. **Simulated profit after fees:** -136.82 on 201 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.94
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 201 trades at the live 0.11 coefficient -154.09 · zero fee -27.50. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 376/765 · 10s 344/765 · 20s 293/765 · 30s 201/765
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 532 runs, stalls over 5s 53/877651 loops, longest BTC price gap 21.8s · checks with no market quote 1199/27423 (book fallback used 10423) · bad close samples 112 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 201/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 201/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 470/764 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 201 tickets at every delay (right 89/201): 5s -190.01 · 10s -196.20 · 20s -189.79 · 30s -136.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 175, of which right 122/175. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5027 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4987 | 66.1% | 65.7% | +0.005 | -0.008 to +0.017 | $+225.40 | NO EDGE |
| Lean (bet the side BTC is on now) | 4990 | 67.9% | 67.9% | +0.000 | -0.013 to +0.013 | $+7.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2472 | 44.5% | 37.9% | +0.066 | +0.049 to +0.084 | $+1642.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 944 | 64.1% | 50.6% | +0.135 | +0.105 to +0.165 | $+1273.04 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (5292 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5239 | 66.1% | 64.5% | +0.016 | +0.004 to +0.028 | $+843.16 | PASSES |
| Lean (bet the side BTC is on now) | 5245 | 72.7% | 72.0% | +0.007 | -0.004 to +0.019 | $+382.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3001 | 36.9% | 32.4% | +0.045 | +0.030 to +0.060 | $+1347.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 568 | 62.9% | 51.3% | +0.115 | +0.077 to +0.154 | $+655.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1874 -> **model is sharper**

## 3:00 left (5345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5265 | 66.2% | 63.6% | +0.027 | +0.016 to +0.038 | $+1419.55 | PASSES |
| Lean (bet the side BTC is on now) | 5272 | 75.9% | 75.4% | +0.006 | -0.005 to +0.017 | $+295.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3365 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1350.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 191 | 84.3% | 72.1% | +0.122 | +0.070 to +0.174 | $+233.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1683 -> **model is sharper**

## 2:00 left (5383 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5017 | 61.9% | 59.8% | +0.022 | +0.012 to +0.032 | $+1089.31 | PASSES |
| Lean (bet the side BTC is on now) | 4934 | 82.6% | 80.4% | +0.023 | +0.013 to +0.033 | $+1122.60 | PASSES |
| Edge (model beats the ask by 3c+) | 4024 | 21.0% | 19.3% | +0.017 | +0.007 to +0.028 | $+702.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 141 | 92.2% | 73.0% | +0.192 | +0.146 to +0.237 | $+270.19 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1269 vs market 0.1267 -> **market is sharper**

## 1:00 left (5336 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3957 | 49.2% | 46.3% | +0.028 | +0.019 to +0.038 | $+1120.54 | PASSES |
| Lean (bet the side BTC is on now) | 3273 | 86.9% | 81.9% | +0.050 | +0.038 to +0.061 | $+1620.42 | PASSES |
| Edge (model beats the ask by 3c+) | 4706 | 14.6% | 11.6% | +0.030 | +0.023 to +0.037 | $+1409.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0880 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5600, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5599, bias $-2.78, sd $32.54 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6459 | 3290 | 55% | 57% |
| 60%-70% | 5941 | 3571 | 65% | 70% |
| 70%-80% | 4712 | 3184 | 75% | 83% |
| 80%-90% | 9260 | 4209 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5586 | 26203 | 0.1543 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5634 (5586 with decision logging, v16+)
- Markets with a signal: 1682
- Alerts attempted: 781 · delivered: 765 · delivery failed: 16
- Simulated fills (quote available, size not verified): 201
- Expired alerts: 564 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 690 markets, would have won 473, +668.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 293 markets, would have won 236, +810.37 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 714/765 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5846 · valid comparisons: 5336
- Missing/untrusted: 112 sampling gaps (>6s hole or <20 samples), 360 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.40, worst $359.05
- Coinbase would have named the wrong winner: 120/5336 (2.2%)
- Rounds settling within $10 of the target: 596, wrong winner 114 (19%)
- Rounds settling within $25 of the target: 1462, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2593, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 764 (goal: 300)
- Simulated paper trades: 201 · no-trade (expired/unconfirmed): 563
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 89/201 = 44% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -136.82 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 781
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 376/764 | 388 | 0 | +573.18 |
| 10s | 344/764 | 420 | 0 | +506.33 |
| 20s | 293/764 | 471 | 0 | +242.00 |
| 30s | 201/764 | 563 | 0 | -136.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 532 · loops: 877651 · loops over 5s: 53 (0.01%)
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
