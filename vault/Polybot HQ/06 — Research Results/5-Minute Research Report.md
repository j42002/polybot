---
polybot_auto: true
updated: 2026-12-06 00:32 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 00:21 UTC | 14117 checkpoints logged | 13590 graded | 2876 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2828 settled rounds observed · 442 alerts (435 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2732 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 200
2. **Model vs market accuracy (Brier, lower is better):** model 0.1558 vs market 0.1589 on 2828 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 204/435 · 10s 192/435 · 20s 165/435 · 30s 120/435
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 267 runs, stalls over 5s 21/440480 loops, longest BTC price gap 21.8s · checks with no market quote 430/13845 (book fallback used 5529) · bad close samples 57 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 258/434 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 84, of which right 57/84. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2592 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2580 | 66.9% | 65.3% | +0.016 | -0.002 to +0.033 | $+404.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 2583 | 67.9% | 67.5% | +0.004 | -0.013 to +0.022 | $+113.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1342 | 45.9% | 39.2% | +0.067 | +0.043 to +0.091 | $+902.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 568 | 62.3% | 50.8% | +0.115 | +0.076 to +0.155 | $+654.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2108 -> **model is sharper**

## 3:30 left (2745 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2724 | 65.7% | 64.2% | +0.014 | -0.002 to +0.031 | $+388.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 2730 | 72.4% | 71.6% | +0.008 | -0.008 to +0.024 | $+222.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1600 | 37.8% | 33.4% | +0.043 | +0.022 to +0.064 | $+688.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 310 | 60.6% | 51.1% | +0.095 | +0.042 to +0.148 | $+295.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1884 -> **model is sharper**

## 3:00 left (2767 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2734 | 67.2% | 63.9% | +0.033 | +0.018 to +0.049 | $+910.43 | PASSES |
| Lean (bet the side BTC is on now) | 2737 | 75.8% | 75.2% | +0.007 | -0.009 to +0.022 | $+178.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1772 | 32.3% | 28.8% | +0.035 | +0.016 to +0.053 | $+611.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 122 | 86.9% | 72.1% | +0.148 | +0.087 to +0.209 | $+180.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1675 -> **model is sharper**

## 2:00 left (2762 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2566 | 61.1% | 59.5% | +0.015 | +0.001 to +0.029 | $+391.73 | PASSES |
| Lean (bet the side BTC is on now) | 2519 | 81.7% | 80.2% | +0.015 | +0.001 to +0.029 | $+377.41 | PASSES |
| Edge (model beats the ask by 3c+) | 2089 | 20.8% | 19.7% | +0.012 | -0.002 to +0.026 | $+242.27 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1280 -> **market is sharper**

## 1:00 left (2724 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2000 | 49.4% | 46.2% | +0.032 | +0.018 to +0.045 | $+632.70 | PASSES |
| Lean (bet the side BTC is on now) | 1650 | 86.1% | 81.5% | +0.046 | +0.030 to +0.063 | $+762.60 | PASSES |
| Edge (model beats the ask by 3c+) | 2422 | 14.5% | 11.7% | +0.028 | +0.018 to +0.038 | $+679.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2871, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2870, bias $-5.03, sd $39.30 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3302 | 1681 | 55% | 57% |
| 60%-70% | 2998 | 1810 | 65% | 71% |
| 70%-80% | 2462 | 1633 | 75% | 81% |
| 80%-90% | 4817 | 2141 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2828 | 13410 | 0.1558 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2876 (2828 with decision logging, v16+)
- Markets with a signal: 972
- Alerts attempted: 442 · delivered: 435 · delivery failed: 7
- Simulated fills (quote available, size not verified): 120
- Expired alerts: 315 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 386 markets, would have won 258, +284.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 196 markets, would have won 153, +506.37 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 397/435 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2932 · valid comparisons: 2732
- Missing/untrusted: 57 sampling gaps (>6s hole or <20 samples), 135 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.53, typical gap $8.92, worst $359.05
- Coinbase would have named the wrong winner: 83/2732 (3.0%)
- Rounds settling within $10 of the target: 302, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 749, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1310, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 434 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 314
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 442
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 204/434 | 230 | 0 | +107.45 |
| 10s | 192/434 | 242 | 0 | +75.71 |
| 20s | 165/434 | 269 | 0 | -25.13 |
| 30s | 120/434 | 314 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 267 · loops: 440480 · loops over 5s: 21 (0.00%)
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
