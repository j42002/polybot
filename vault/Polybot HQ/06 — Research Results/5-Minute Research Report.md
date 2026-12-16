---
polybot_auto: true
updated: 2026-12-16 07:34 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-16 07:00 UTC | 27434 checkpoints logged | 26123 graded | 5580 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5532 settled rounds observed · 779 alerts (763 delivered) · **199 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5285 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 506
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5532 rounds -> model sharper
3. **Simulated profit after fees:** -141.12 on 199 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.92
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 199 trades at the live 0.11 coefficient -158.18 · zero fee -33.14. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 374/763 · 10s 342/763 · 20s 291/763 · 30s 199/763
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 527 runs, stalls over 5s 53/869401 loops, longest BTC price gap 21.8s · checks with no market quote 1198/27162 (book fallback used 10296) · bad close samples 111 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 199/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 199/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 469/762 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 199 tickets at every delay (right 88/199): 5s -197.34 · 10s -203.53 · 20s -197.12 · 30s -141.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 175, of which right 122/175. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4975 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4935 | 66.1% | 65.6% | +0.004 | -0.008 to +0.017 | $+210.94 | NO EDGE |
| Lean (bet the side BTC is on now) | 4938 | 67.9% | 67.9% | +0.000 | -0.012 to +0.013 | $+17.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2449 | 44.7% | 38.0% | +0.067 | +0.050 to +0.085 | $+1651.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 940 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1261.54 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2098 -> **model is sharper**

## 3:30 left (5240 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5187 | 66.3% | 64.6% | +0.017 | +0.006 to +0.029 | $+899.45 | PASSES |
| Lean (bet the side BTC is on now) | 5193 | 72.7% | 72.0% | +0.008 | -0.004 to +0.019 | $+389.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2971 | 37.0% | 32.5% | +0.046 | +0.030 to +0.061 | $+1352.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 564 | 63.1% | 51.4% | +0.117 | +0.079 to +0.156 | $+662.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5292 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5212 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1405.03 | PASSES |
| Lean (bet the side BTC is on now) | 5219 | 75.9% | 75.4% | +0.005 | -0.006 to +0.017 | $+281.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3334 | 31.9% | 27.9% | +0.041 | +0.028 to +0.054 | $+1364.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 188 | 84.0% | 72.1% | +0.120 | +0.067 to +0.172 | $+224.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1685 -> **model is sharper**

## 2:00 left (5331 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4968 | 61.8% | 59.7% | +0.022 | +0.012 to +0.031 | $+1069.11 | PASSES |
| Lean (bet the side BTC is on now) | 4885 | 82.6% | 80.3% | +0.023 | +0.012 to +0.033 | $+1103.51 | PASSES |
| Edge (model beats the ask by 3c+) | 3981 | 21.0% | 19.3% | +0.017 | +0.007 to +0.027 | $+685.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 139 | 92.1% | 73.1% | +0.190 | +0.144 to +0.235 | $+263.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1270 -> **market is sharper**

## 1:00 left (5285 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3924 | 49.3% | 46.4% | +0.030 | +0.020 to +0.039 | $+1161.88 | PASSES |
| Lean (bet the side BTC is on now) | 3243 | 86.8% | 81.9% | +0.049 | +0.038 to +0.061 | $+1599.69 | PASSES |
| Edge (model beats the ask by 3c+) | 4659 | 14.6% | 11.6% | +0.030 | +0.023 to +0.037 | $+1398.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5546, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5545, bias $-2.78, sd $32.63 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6392 | 3254 | 55% | 57% |
| 60%-70% | 5878 | 3532 | 65% | 70% |
| 70%-80% | 4669 | 3152 | 75% | 83% |
| 80%-90% | 9173 | 4169 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5532 | 25943 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5580 (5532 with decision logging, v16+)
- Markets with a signal: 1669
- Alerts attempted: 779 · delivered: 763 · delivery failed: 16
- Simulated fills (quote available, size not verified): 199
- Expired alerts: 564 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 681 markets, would have won 466, +650.56 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 291 markets, would have won 235, +811.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 712/763 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5791 · valid comparisons: 5285
- Missing/untrusted: 111 sampling gaps (>6s hole or <20 samples), 357 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.43, worst $359.05
- Coinbase would have named the wrong winner: 120/5285 (2.3%)
- Rounds settling within $10 of the target: 592, wrong winner 114 (19%)
- Rounds settling within $25 of the target: 1451, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2574, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 762 (goal: 300)
- Simulated paper trades: 199 · no-trade (expired/unconfirmed): 563
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 88/199 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -141.12 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 779
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 374/762 | 388 | 0 | +565.85 |
| 10s | 342/762 | 420 | 0 | +499.00 |
| 20s | 291/762 | 471 | 0 | +234.67 |
| 30s | 199/762 | 563 | 0 | -141.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 527 · loops: 869401 · loops over 5s: 53 (0.01%)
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
