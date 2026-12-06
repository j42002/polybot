---
polybot_auto: true
updated: 2026-12-06 13:38 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 13:38 UTC | 14849 checkpoints logged | 14287 graded | 3022 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2974 settled rounds observed · 456 alerts (449 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2870 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 215
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1589 on 2974 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/449 · 10s 196/449 · 20s 167/449 · 30s 122/449
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 281 runs, stalls over 5s 23/463577 loops, longest BTC price gap 21.8s · checks with no market quote 451/14577 (book fallback used 5793) · bad close samples 59 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 266/448 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2729 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2717 | 66.7% | 65.4% | +0.013 | -0.004 to +0.030 | $+352.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 2720 | 67.8% | 67.6% | +0.003 | -0.014 to +0.020 | $+75.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1404 | 45.7% | 39.0% | +0.067 | +0.043 to +0.090 | $+938.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 588 | 62.2% | 50.7% | +0.115 | +0.076 to +0.154 | $+676.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2110 -> **model is sharper**

## 3:30 left (2884 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2863 | 65.7% | 64.3% | +0.015 | -0.001 to +0.030 | $+417.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 2869 | 72.5% | 71.6% | +0.009 | -0.007 to +0.025 | $+255.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1674 | 37.9% | 33.4% | +0.045 | +0.025 to +0.066 | $+757.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 323 | 61.3% | 51.2% | +0.101 | +0.049 to +0.152 | $+325.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1889 -> **model is sharper**

## 3:00 left (2909 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2874 | 67.3% | 63.8% | +0.034 | +0.019 to +0.049 | $+984.56 | PASSES |
| Lean (bet the side BTC is on now) | 2878 | 75.8% | 75.2% | +0.006 | -0.009 to +0.021 | $+167.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1860 | 32.4% | 28.7% | +0.037 | +0.019 to +0.055 | $+692.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1679 -> **model is sharper**

## 2:00 left (2903 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2698 | 60.9% | 59.4% | +0.016 | +0.002 to +0.029 | $+424.33 | PASSES |
| Lean (bet the side BTC is on now) | 2648 | 81.9% | 80.1% | +0.018 | +0.004 to +0.032 | $+483.80 | PASSES |
| Edge (model beats the ask by 3c+) | 2201 | 20.8% | 19.7% | +0.011 | -0.003 to +0.025 | $+242.76 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1277 -> **market is sharper**

## 1:00 left (2862 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2107 | 49.7% | 46.3% | +0.034 | +0.021 to +0.047 | $+708.85 | PASSES |
| Lean (bet the side BTC is on now) | 1735 | 86.3% | 81.6% | +0.048 | +0.032 to +0.064 | $+829.36 | PASSES |
| Edge (model beats the ask by 3c+) | 2537 | 14.4% | 11.7% | +0.027 | +0.017 to +0.037 | $+681.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3017, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=3016, bias $-4.94, sd $38.84 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3488 | 1772 | 55% | 57% |
| 60%-70% | 3139 | 1895 | 65% | 71% |
| 70%-80% | 2584 | 1714 | 75% | 82% |
| 80%-90% | 5065 | 2251 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2974 | 14107 | 0.1556 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3022 (2974 with decision logging, v16+)
- Markets with a signal: 1007
- Alerts attempted: 456 · delivered: 449 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 327 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 400 markets, would have won 267, +298.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 203 markets, would have won 160, +540.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 410/449 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3085 · valid comparisons: 2870
- Missing/untrusted: 59 sampling gaps (>6s hole or <20 samples), 148 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.37, typical gap $8.75, worst $359.05
- Coinbase would have named the wrong winner: 83/2870 (2.9%)
- Rounds settling within $10 of the target: 313, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 775, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1359, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 448 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 326
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 456
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/448 | 240 | 0 | +157.10 |
| 10s | 196/448 | 252 | 0 | +125.36 |
| 20s | 167/448 | 281 | 0 | +0.52 |
| 30s | 122/448 | 326 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 281 · loops: 463577 · loops over 5s: 23 (0.00%)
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
