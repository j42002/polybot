---
polybot_auto: true
updated: 2026-12-06 09:04 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 08:53 UTC | 14587 checkpoints logged | 14035 graded | 2969 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2921 settled rounds observed · 454 alerts (447 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2819 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 211
2. **Model vs market accuracy (Brier, lower is better):** model 0.1553 vs market 0.1584 on 2921 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/447 · 10s 196/447 · 20s 167/447 · 30s 122/447
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 276 runs, stalls over 5s 23/455327 loops, longest BTC price gap 21.8s · checks with no market quote 441/14315 (book fallback used 5700) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 266/445 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2680 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2668 | 66.9% | 65.3% | +0.016 | -0.001 to +0.034 | $+437.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 2671 | 68.0% | 67.5% | +0.005 | -0.012 to +0.022 | $+136.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1377 | 45.9% | 39.1% | +0.068 | +0.045 to +0.092 | $+938.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 582 | 62.7% | 50.7% | +0.120 | +0.081 to +0.159 | $+699.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2106 -> **model is sharper**

## 3:30 left (2834 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2813 | 65.9% | 64.3% | +0.016 | +0.000 to +0.032 | $+451.98 | PASSES |
| Lean (bet the side BTC is on now) | 2819 | 72.7% | 71.6% | +0.011 | -0.005 to +0.027 | $+299.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1642 | 37.9% | 33.5% | +0.045 | +0.024 to +0.065 | $+737.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 321 | 61.4% | 51.1% | +0.102 | +0.051 to +0.154 | $+328.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1880 -> **model is sharper**

## 3:00 left (2857 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2824 | 67.3% | 63.9% | +0.034 | +0.019 to +0.049 | $+970.03 | PASSES |
| Lean (bet the side BTC is on now) | 2827 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+209.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1823 | 32.2% | 28.8% | +0.034 | +0.016 to +0.052 | $+625.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1669 -> **model is sharper**

## 2:00 left (2852 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2651 | 60.8% | 59.3% | +0.015 | +0.001 to +0.028 | $+384.62 | PASSES |
| Lean (bet the side BTC is on now) | 2601 | 81.9% | 80.2% | +0.017 | +0.003 to +0.030 | $+429.23 | PASSES |
| Edge (model beats the ask by 3c+) | 2159 | 20.7% | 19.6% | +0.010 | -0.003 to +0.024 | $+221.99 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 78 | 88.5% | 72.6% | +0.159 | +0.087 to +0.231 | $+124.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1273 -> **market is sharper**

## 1:00 left (2812 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2068 | 49.5% | 46.2% | +0.032 | +0.019 to +0.046 | $+669.22 | PASSES |
| Lean (bet the side BTC is on now) | 1702 | 86.3% | 81.5% | +0.047 | +0.031 to +0.063 | $+803.89 | PASSES |
| Edge (model beats the ask by 3c+) | 2498 | 14.5% | 11.8% | +0.027 | +0.017 to +0.037 | $+672.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2964, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2963, bias $-4.96, sd $38.99 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3422 | 1738 | 55% | 57% |
| 60%-70% | 3081 | 1864 | 65% | 71% |
| 70%-80% | 2536 | 1684 | 75% | 82% |
| 80%-90% | 4985 | 2214 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2921 | 13855 | 0.1553 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2969 (2921 with decision logging, v16+)
- Markets with a signal: 999
- Alerts attempted: 454 · delivered: 447 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 325 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 395 markets, would have won 265, +308.14 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 202 markets, would have won 159, +536.75 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 408/447 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3030 · valid comparisons: 2819
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 145 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.40, typical gap $8.82, worst $359.05
- Coinbase would have named the wrong winner: 83/2819 (2.9%)
- Rounds settling within $10 of the target: 308, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 766, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1340, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 445 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 323
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 454
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/445 | 237 | 0 | +157.10 |
| 10s | 196/445 | 249 | 0 | +125.36 |
| 20s | 167/445 | 278 | 0 | +0.52 |
| 30s | 122/445 | 323 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 276 · loops: 455327 · loops over 5s: 23 (0.01%)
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
