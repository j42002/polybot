---
polybot_auto: true
updated: 2026-12-05 10:58 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 10:08 UTC | 13337 checkpoints logged | 12851 graded | 2722 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2674 settled rounds observed · 413 alerts (407 delivered) · **117 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2582 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 185
2. **Model vs market accuracy (Brier, lower is better):** model 0.1555 vs market 0.1584 on 2674 rounds -> model sharper
3. **Simulated profit after fees:** -157.26 on 117 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.43 to +0.74
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 117 trades at the live 0.11 coefficient -167.26 · zero fee -94.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 199/407 · 10s 188/407 · 20s 161/407 · 30s 117/407
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 252 runs, stalls over 5s 20/415736 loops, longest BTC price gap 21.8s · checks with no market quote 394/13065 (book fallback used 5236) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 117/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 117/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 244/407 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 117 tickets at every delay (right 49/117): 5s -168.84 · 10s -174.08 · 20s -163.70 · 30s -157.26. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 82, of which right 56/82. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2449 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2437 | 67.1% | 65.5% | +0.016 | -0.002 to +0.034 | $+382.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 2440 | 68.0% | 67.8% | +0.002 | -0.016 to +0.020 | $+49.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1264 | 45.6% | 39.1% | +0.065 | +0.040 to +0.090 | $+823.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 527 | 62.8% | 51.0% | +0.118 | +0.077 to +0.159 | $+621.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2103 -> **model is sharper**

## 3:30 left (2595 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2574 | 65.8% | 64.4% | +0.014 | -0.002 to +0.031 | $+372.68 | NO EDGE |
| Lean (bet the side BTC is on now) | 2580 | 72.7% | 71.7% | +0.010 | -0.007 to +0.026 | $+250.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1515 | 37.5% | 33.3% | +0.042 | +0.021 to +0.063 | $+634.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 291 | 59.8% | 50.7% | +0.090 | +0.035 to +0.146 | $+263.21 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1878 -> **model is sharper**

## 3:00 left (2616 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2584 | 67.6% | 64.0% | +0.035 | +0.020 to +0.051 | $+909.89 | PASSES |
| Lean (bet the side BTC is on now) | 2587 | 76.0% | 75.4% | +0.007 | -0.009 to +0.022 | $+176.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1673 | 31.8% | 28.7% | +0.031 | +0.012 to +0.049 | $+512.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 117 | 86.3% | 72.0% | +0.144 | +0.080 to +0.207 | $+168.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1660 -> **model is sharper**

## 2:00 left (2614 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2425 | 60.8% | 59.6% | +0.012 | -0.002 to +0.027 | $+298.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 2379 | 81.6% | 80.4% | +0.012 | -0.003 to +0.026 | $+280.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1974 | 20.5% | 19.4% | +0.011 | -0.003 to +0.025 | $+216.36 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 69 | 87.0% | 72.5% | +0.145 | +0.064 to +0.225 | $+99.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1280 -> **market is sharper**

## 1:00 left (2577 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1893 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+571.30 | PASSES |
| Lean (bet the side BTC is on now) | 1556 | 86.0% | 81.4% | +0.045 | +0.029 to +0.062 | $+706.88 | PASSES |
| Edge (model beats the ask by 3c+) | 2294 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+635.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0845 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2717, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2716, bias $-4.63, sd $37.27 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3080 | 1567 | 55% | 57% |
| 60%-70% | 2822 | 1705 | 65% | 71% |
| 70%-80% | 2340 | 1554 | 75% | 81% |
| 80%-90% | 4598 | 2034 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2674 | 12671 | 0.1555 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2722 (2674 with decision logging, v16+)
- Markets with a signal: 907
- Alerts attempted: 413 · delivered: 407 · delivery failed: 6
- Simulated fills (quote available, size not verified): 117
- Expired alerts: 290 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 359 markets, would have won 236, +225.81 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 182 markets, would have won 143, +477.40 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 370/407 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2767 · valid comparisons: 2582
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 124 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.73, typical gap $9.05, worst $359.05
- Coinbase would have named the wrong winner: 81/2582 (3.1%)
- Rounds settling within $10 of the target: 295, wrong winner 75 (25%)
- Rounds settling within $25 of the target: 733, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1275, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 407 (goal: 300)
- Simulated paper trades: 117 · no-trade (expired/unconfirmed): 290
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/117 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -157.26 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 413
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 199/407 | 208 | 0 | +135.19 |
| 10s | 188/407 | 219 | 0 | +117.84 |
| 20s | 161/407 | 246 | 0 | +17.00 |
| 30s | 117/407 | 290 | 0 | -157.26 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 252 · loops: 415736 · loops over 5s: 20 (0.00%)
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
