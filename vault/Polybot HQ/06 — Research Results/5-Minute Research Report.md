---
polybot_auto: true
updated: 2026-12-06 21:13 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 21:13 UTC | 15267 checkpoints logged | 14680 graded | 3106 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3058 settled rounds observed · 472 alerts (465 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 84/2950 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 223
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1588 on 3058 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 212/465 · 10s 199/465 · 20s 169/465 · 30s 122/465
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 289 runs, stalls over 5s 23/476777 loops, longest BTC price gap 21.8s · checks with no market quote 472/14995 (book fallback used 5939) · bad close samples 61 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 278/464 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 90, of which right 62/90. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2789 | 66.8% | 65.3% | +0.015 | -0.002 to +0.032 | $+416.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 2792 | 68.0% | 67.5% | +0.005 | -0.012 to +0.022 | $+137.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1442 | 45.8% | 39.0% | +0.068 | +0.044 to +0.091 | $+973.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 602 | 62.8% | 50.8% | +0.120 | +0.082 to +0.159 | $+724.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2106 -> **model is sharper**

## 3:30 left (2963 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2942 | 65.8% | 64.3% | +0.015 | -0.000 to +0.031 | $+449.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 2948 | 72.6% | 71.7% | +0.009 | -0.006 to +0.025 | $+273.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1728 | 38.0% | 33.5% | +0.045 | +0.025 to +0.065 | $+778.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 333 | 61.9% | 51.2% | +0.106 | +0.056 to +0.157 | $+354.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1880 -> **model is sharper**

## 3:00 left (2988 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2953 | 67.2% | 63.9% | +0.033 | +0.018 to +0.047 | $+964.69 | PASSES |
| Lean (bet the side BTC is on now) | 2957 | 75.8% | 75.3% | +0.005 | -0.010 to +0.020 | $+152.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1912 | 32.1% | 28.5% | +0.035 | +0.018 to +0.053 | $+671.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 124 | 87.1% | 72.1% | +0.150 | +0.090 to +0.210 | $+185.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1672 -> **model is sharper**

## 2:00 left (2985 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2776 | 60.6% | 59.1% | +0.015 | +0.001 to +0.028 | $+410.93 | PASSES |
| Lean (bet the side BTC is on now) | 2723 | 82.0% | 80.2% | +0.018 | +0.004 to +0.032 | $+492.46 | PASSES |
| Edge (model beats the ask by 3c+) | 2264 | 21.0% | 19.6% | +0.015 | +0.001 to +0.028 | $+332.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1287 vs market 0.1284 -> **market is sharper**

## 1:00 left (2943 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2168 | 49.4% | 46.2% | +0.033 | +0.020 to +0.045 | $+704.72 | PASSES |
| Lean (bet the side BTC is on now) | 1783 | 86.4% | 81.4% | +0.049 | +0.034 to +0.065 | $+879.08 | PASSES |
| Edge (model beats the ask by 3c+) | 2613 | 14.8% | 11.8% | +0.029 | +0.020 to +0.039 | $+768.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3101, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3100, bias $-4.88, sd $38.62 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3581 | 1819 | 55% | 57% |
| 60%-70% | 3227 | 1949 | 65% | 71% |
| 70%-80% | 2645 | 1754 | 75% | 82% |
| 80%-90% | 5216 | 2318 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3058 | 14500 | 0.1552 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3106 (3058 with decision logging, v16+)
- Markets with a signal: 1032
- Alerts attempted: 472 · delivered: 465 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 343 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 405 markets, would have won 272, +320.94 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 207 markets, would have won 164, +559.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 426/465 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3173 · valid comparisons: 2950
- Missing/untrusted: 61 sampling gaps (>6s hole or <20 samples), 154 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.29, typical gap $8.66, worst $359.05
- Coinbase would have named the wrong winner: 84/2950 (2.8%)
- Rounds settling within $10 of the target: 317, wrong winner 78 (25%)
- Rounds settling within $25 of the target: 789, wrong winner 84 (11%)
- Rounds settling within $50 of the target: 1381, wrong winner 84 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 464 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 342
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 472
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 212/464 | 252 | 0 | +175.65 |
| 10s | 199/464 | 265 | 0 | +138.86 |
| 20s | 169/464 | 295 | 0 | +3.25 |
| 30s | 122/464 | 342 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 289 · loops: 476777 · loops over 5s: 23 (0.00%)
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
