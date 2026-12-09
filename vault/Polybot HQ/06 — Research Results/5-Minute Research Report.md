---
polybot_auto: true
updated: 2026-12-09 01:29 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-09 01:23 UTC | 18136 checkpoints logged | 17466 graded | 3695 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3647 settled rounds observed · 540 alerts (533 delivered) · **143 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3484 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 294
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1579 on 3647 rounds -> model sharper
3. **Simulated profit after fees:** -185.38 on 143 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.22 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 143 trades at the live 0.11 coefficient -197.67 · zero fee -107.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 250/533 · 10s 233/533 · 20s 197/533 · 30s 143/533
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 344 runs, stalls over 5s 32/567512 loops, longest BTC price gap 21.8s · checks with no market quote 559/17864 (book fallback used 6840) · bad close samples 73 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 143/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 143/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 320/532 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 143 tickets at every delay (right 59/143): 5s -218.44 · 10s -223.50 · 20s -209.44 · 30s -185.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 107, of which right 75/107. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3330 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3293 | 66.7% | 65.5% | +0.012 | -0.004 to +0.028 | $+391.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 3296 | 68.1% | 67.7% | +0.004 | -0.012 to +0.019 | $+122.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1676 | 44.9% | 38.2% | +0.067 | +0.046 to +0.088 | $+1121.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 668 | 63.0% | 50.5% | +0.125 | +0.089 to +0.162 | $+837.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2109 -> **model is sharper**

## 3:30 left (3531 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3483 | 66.5% | 64.5% | +0.020 | +0.006 to +0.034 | $+689.72 | PASSES |
| Lean (bet the side BTC is on now) | 3489 | 72.9% | 71.8% | +0.011 | -0.003 to +0.026 | $+392.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2028 | 37.2% | 32.9% | +0.044 | +0.025 to +0.062 | $+883.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 387 | 62.3% | 51.4% | +0.108 | +0.062 to +0.155 | $+419.17 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1861 -> **model is sharper**

## 3:00 left (3556 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3491 | 67.0% | 64.1% | +0.029 | +0.016 to +0.043 | $+1023.63 | PASSES |
| Lean (bet the side BTC is on now) | 3495 | 75.9% | 75.4% | +0.004 | -0.009 to +0.018 | $+150.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2250 | 31.4% | 28.0% | +0.034 | +0.018 to +0.050 | $+763.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 139 | 87.1% | 72.1% | +0.149 | +0.092 to +0.206 | $+207.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1666 -> **model is sharper**

## 2:00 left (3550 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3274 | 60.9% | 59.1% | +0.018 | +0.005 to +0.030 | $+575.98 | PASSES |
| Lean (bet the side BTC is on now) | 3209 | 82.1% | 80.2% | +0.019 | +0.006 to +0.031 | $+605.31 | PASSES |
| Edge (model beats the ask by 3c+) | 2678 | 20.7% | 19.2% | +0.015 | +0.003 to +0.027 | $+398.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 90 | 90.0% | 72.9% | +0.171 | +0.108 to +0.234 | $+153.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1271 -> **market is sharper**

## 1:00 left (3499 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2566 | 49.5% | 46.1% | +0.034 | +0.022 to +0.046 | $+873.80 | PASSES |
| Lean (bet the side BTC is on now) | 2098 | 86.4% | 81.4% | +0.050 | +0.036 to +0.064 | $+1050.23 | PASSES |
| Edge (model beats the ask by 3c+) | 3082 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+915.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3664, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3663, bias $-4.34, sd $36.92 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4303 | 2168 | 55% | 57% |
| 60%-70% | 3834 | 2319 | 65% | 71% |
| 70%-80% | 3114 | 2086 | 75% | 82% |
| 80%-90% | 6204 | 2760 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3647 | 17286 | 0.1543 | 0.1579 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3695 (3647 with decision logging, v16+)
- Markets with a signal: 1164
- Alerts attempted: 540 · delivered: 533 · delivery failed: 7
- Simulated fills (quote available, size not verified): 143
- Expired alerts: 390 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 465 markets, would have won 316, +414.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 220 markets, would have won 176, +604.08 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 492/533 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3778 · valid comparisons: 3484
- Missing/untrusted: 73 sampling gaps (>6s hole or <20 samples), 189 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.70, typical gap $8.21, worst $359.05
- Coinbase would have named the wrong winner: 91/3484 (2.6%)
- Rounds settling within $10 of the target: 359, wrong winner 85 (24%)
- Rounds settling within $25 of the target: 903, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1596, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 532 (goal: 300)
- Simulated paper trades: 143 · no-trade (expired/unconfirmed): 389
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 59/143 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -185.38 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 540
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 250/532 | 282 | 0 | +234.61 |
| 10s | 233/532 | 299 | 0 | +187.24 |
| 20s | 197/532 | 335 | 0 | +19.46 |
| 30s | 143/532 | 389 | 0 | -185.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 344 · loops: 567512 · loops over 5s: 32 (0.01%)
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
