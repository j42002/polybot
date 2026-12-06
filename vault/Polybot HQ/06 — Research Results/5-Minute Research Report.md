---
polybot_auto: true
updated: 2026-12-06 18:03 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 17:25 UTC | 15060 checkpoints logged | 14493 graded | 3065 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3017 settled rounds observed · 465 alerts (458 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2911 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 218
2. **Model vs market accuracy (Brier, lower is better):** model 0.1552 vs market 0.1587 on 3017 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 209/458 · 10s 196/458 · 20s 167/458 · 30s 122/458
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 285 runs, stalls over 5s 23/470177 loops, longest BTC price gap 21.8s · checks with no market quote 453/14788 (book fallback used 5869) · bad close samples 60 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 273/457 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 87, of which right 60/87. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2769 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2757 | 66.8% | 65.4% | +0.015 | -0.002 to +0.032 | $+410.40 | NO EDGE |
| Lean (bet the side BTC is on now) | 2760 | 67.9% | 67.5% | +0.004 | -0.013 to +0.021 | $+107.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1428 | 45.7% | 39.0% | +0.067 | +0.044 to +0.090 | $+956.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 597 | 62.5% | 50.8% | +0.117 | +0.078 to +0.155 | $+698.25 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2106 -> **model is sharper**

## 3:30 left (2927 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2906 | 65.8% | 64.2% | +0.016 | -0.000 to +0.031 | $+451.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 2912 | 72.7% | 71.7% | +0.010 | -0.006 to +0.026 | $+293.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1705 | 38.1% | 33.5% | +0.045 | +0.025 to +0.065 | $+770.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 329 | 62.0% | 51.4% | +0.106 | +0.055 to +0.157 | $+349.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1883 -> **model is sharper**

## 3:00 left (2951 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2916 | 67.2% | 63.9% | +0.034 | +0.019 to +0.048 | $+982.17 | PASSES |
| Lean (bet the side BTC is on now) | 2920 | 75.8% | 75.3% | +0.006 | -0.009 to +0.020 | $+162.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1887 | 32.2% | 28.6% | +0.036 | +0.018 to +0.054 | $+678.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1673 -> **model is sharper**

## 2:00 left (2944 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2737 | 60.8% | 59.4% | +0.015 | +0.001 to +0.028 | $+401.60 | PASSES |
| Lean (bet the side BTC is on now) | 2686 | 82.1% | 80.1% | +0.019 | +0.005 to +0.033 | $+514.87 | PASSES |
| Edge (model beats the ask by 3c+) | 2233 | 20.9% | 19.6% | +0.012 | -0.001 to +0.026 | $+275.12 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1285 vs market 0.1276 -> **market is sharper**

## 1:00 left (2902 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2137 | 49.3% | 46.2% | +0.031 | +0.018 to +0.044 | $+669.80 | PASSES |
| Lean (bet the side BTC is on now) | 1759 | 86.4% | 81.5% | +0.049 | +0.034 to +0.065 | $+867.74 | PASSES |
| Edge (model beats the ask by 3c+) | 2575 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+728.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3060, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=3059, bias $-5.01, sd $38.77 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3535 | 1796 | 55% | 57% |
| 60%-70% | 3187 | 1924 | 65% | 71% |
| 70%-80% | 2622 | 1739 | 75% | 82% |
| 80%-90% | 5138 | 2282 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3017 | 14313 | 0.1552 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3065 (3017 with decision logging, v16+)
- Markets with a signal: 1022
- Alerts attempted: 465 · delivered: 458 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 336 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 403 markets, would have won 270, +312.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 206 markets, would have won 163, +553.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 419/458 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3129 · valid comparisons: 2911
- Missing/untrusted: 60 sampling gaps (>6s hole or <20 samples), 150 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.34, typical gap $8.70, worst $359.05
- Coinbase would have named the wrong winner: 83/2911 (2.9%)
- Rounds settling within $10 of the target: 315, wrong winner 77 (24%)
- Rounds settling within $25 of the target: 781, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1370, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 457 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 335
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 465
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 209/457 | 248 | 0 | +162.15 |
| 10s | 196/457 | 261 | 0 | +125.36 |
| 20s | 167/457 | 290 | 0 | +0.52 |
| 30s | 122/457 | 335 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 285 · loops: 470177 · loops over 5s: 23 (0.00%)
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
