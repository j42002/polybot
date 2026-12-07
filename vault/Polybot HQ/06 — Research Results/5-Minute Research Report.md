---
polybot_auto: true
updated: 2026-12-07 12:23 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-07 12:23 UTC | 16102 checkpoints logged | 15511 graded | 3279 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3231 settled rounds observed · 495 alerts (488 delivered) · **126 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3089 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 260
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1584 on 3231 rounds -> model sharper
3. **Simulated profit after fees:** -180.91 on 126 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 126 trades at the live 0.11 coefficient -191.67 · zero fee -112.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 222/488 · 10s 209/488 · 20s 175/488 · 30s 126/488
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 305 runs, stalls over 5s 23/503177 loops, longest BTC price gap 21.8s · checks with no market quote 480/15830 (book fallback used 6042) · bad close samples 65 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 126/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 126/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 294/487 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 126 tickets at every delay (right 52/126): 5s -196.87 · 10s -202.07 · 20s -186.77 · 30s -180.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 96, of which right 67/96. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2968 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2931 | 66.9% | 65.4% | +0.015 | -0.002 to +0.032 | $+440.52 | NO EDGE |
| Lean (bet the side BTC is on now) | 2934 | 68.1% | 67.6% | +0.004 | -0.012 to +0.021 | $+130.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1521 | 45.6% | 38.7% | +0.069 | +0.046 to +0.091 | $+1048.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 626 | 63.1% | 50.7% | +0.124 | +0.087 to +0.162 | $+779.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2105 -> **model is sharper**

## 3:30 left (3131 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3083 | 66.0% | 64.3% | +0.017 | +0.002 to +0.032 | $+522.46 | PASSES |
| Lean (bet the side BTC is on now) | 3089 | 72.7% | 71.7% | +0.009 | -0.006 to +0.025 | $+288.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1806 | 37.8% | 33.3% | +0.045 | +0.025 to +0.064 | $+810.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 347 | 62.2% | 51.4% | +0.109 | +0.059 to +0.158 | $+376.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1835 vs market 0.1872 -> **model is sharper**

## 3:00 left (3155 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3093 | 67.2% | 64.0% | +0.032 | +0.018 to +0.046 | $+986.60 | PASSES |
| Lean (bet the side BTC is on now) | 3097 | 75.9% | 75.4% | +0.005 | -0.009 to +0.020 | $+162.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2004 | 31.8% | 28.4% | +0.034 | +0.017 to +0.051 | $+683.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 129 | 86.8% | 72.1% | +0.147 | +0.088 to +0.206 | $+189.67 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1664 -> **model is sharper**

## 2:00 left (3151 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2905 | 60.7% | 59.3% | +0.014 | +0.001 to +0.027 | $+412.06 | PASSES |
| Lean (bet the side BTC is on now) | 2847 | 82.0% | 80.3% | +0.017 | +0.004 to +0.031 | $+489.99 | PASSES |
| Edge (model beats the ask by 3c+) | 2378 | 20.7% | 19.3% | +0.014 | +0.000 to +0.027 | $+322.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1284 vs market 0.1279 -> **market is sharper**

## 1:00 left (3106 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2275 | 49.1% | 45.9% | +0.032 | +0.020 to +0.045 | $+735.16 | PASSES |
| Lean (bet the side BTC is on now) | 1860 | 86.5% | 81.5% | +0.050 | +0.035 to +0.065 | $+926.98 | PASSES |
| Edge (model beats the ask by 3c+) | 2739 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+812.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0824 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3248, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3247, bias $-4.81, sd $38.32 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3787 | 1917 | 55% | 57% |
| 60%-70% | 3403 | 2057 | 65% | 71% |
| 70%-80% | 2804 | 1864 | 75% | 82% |
| 80%-90% | 5506 | 2444 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3231 | 15331 | 0.1548 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3279 (3231 with decision logging, v16+)
- Markets with a signal: 1072
- Alerts attempted: 495 · delivered: 488 · delivery failed: 7
- Simulated fills (quote available, size not verified): 126
- Expired alerts: 362 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 421 markets, would have won 284, +346.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 213 markets, would have won 169, +574.16 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 448/488 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3349 · valid comparisons: 3089
- Missing/untrusted: 65 sampling gaps (>6s hole or <20 samples), 163 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.23, typical gap $8.51, worst $359.05
- Coinbase would have named the wrong winner: 88/3089 (2.8%)
- Rounds settling within $10 of the target: 328, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 820, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1437, wrong winner 88 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 487 (goal: 300)
- Simulated paper trades: 126 · no-trade (expired/unconfirmed): 361
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/126 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -180.91 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 495
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 222/487 | 265 | 0 | +215.64 |
| 10s | 209/487 | 278 | 0 | +178.85 |
| 20s | 175/487 | 312 | 0 | -8.68 |
| 30s | 126/487 | 361 | 0 | -180.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 305 · loops: 503177 · loops over 5s: 23 (0.00%)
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
