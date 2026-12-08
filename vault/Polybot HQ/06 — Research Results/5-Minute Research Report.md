---
polybot_auto: true
updated: 2026-12-08 14:57 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-08 14:57 UTC | 17563 checkpoints logged | 16918 graded | 3578 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3530 settled rounds observed · 529 alerts (522 delivered) · **139 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3372 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 285
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1581 on 3530 rounds -> model sharper
3. **Simulated profit after fees:** -163.20 on 139 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.13 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 139 trades at the live 0.11 coefficient -175.14 · zero fee -87.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 240/522 · 10s 225/522 · 20s 190/522 · 30s 139/522
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 333 runs, stalls over 5s 28/549369 loops, longest BTC price gap 21.8s · checks with no market quote 531/17291 (book fallback used 6632) · bad close samples 71 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 139/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 139/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 315/521 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 139 tickets at every delay (right 58/139): 5s -197.49 · 10s -202.55 · 20s -187.25 · 30s -163.20. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3230 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3193 | 66.7% | 65.5% | +0.012 | -0.004 to +0.028 | $+380.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 3196 | 68.0% | 67.7% | +0.003 | -0.013 to +0.019 | $+92.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1633 | 45.2% | 38.3% | +0.069 | +0.047 to +0.090 | $+1123.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 659 | 63.0% | 50.5% | +0.125 | +0.088 to +0.161 | $+821.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2108 -> **model is sharper**

## 3:30 left (3421 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3373 | 66.6% | 64.5% | +0.021 | +0.006 to +0.035 | $+691.99 | PASSES |
| Lean (bet the side BTC is on now) | 3379 | 72.9% | 71.8% | +0.011 | -0.003 to +0.026 | $+380.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1973 | 37.7% | 32.9% | +0.047 | +0.029 to +0.066 | $+931.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 377 | 62.9% | 51.4% | +0.115 | +0.068 to +0.162 | $+432.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1867 -> **model is sharper**

## 3:00 left (3443 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3379 | 67.3% | 64.2% | +0.032 | +0.018 to +0.045 | $+1071.21 | PASSES |
| Lean (bet the side BTC is on now) | 3383 | 75.8% | 75.5% | +0.003 | -0.011 to +0.016 | $+91.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2195 | 31.8% | 28.1% | +0.037 | +0.021 to +0.053 | $+813.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 87.7% | 72.1% | +0.156 | +0.100 to +0.212 | $+215.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1666 -> **model is sharper**

## 2:00 left (3437 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3166 | 60.8% | 59.1% | +0.017 | +0.004 to +0.029 | $+526.81 | PASSES |
| Lean (bet the side BTC is on now) | 3103 | 82.2% | 80.3% | +0.019 | +0.007 to +0.032 | $+597.52 | PASSES |
| Edge (model beats the ask by 3c+) | 2592 | 20.7% | 19.2% | +0.015 | +0.002 to +0.027 | $+387.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 85 | 89.4% | 72.7% | +0.167 | +0.100 to +0.233 | $+141.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1272 -> **market is sharper**

## 1:00 left (3387 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2485 | 49.3% | 46.1% | +0.033 | +0.021 to +0.045 | $+813.21 | PASSES |
| Lean (bet the side BTC is on now) | 2029 | 86.4% | 81.3% | +0.051 | +0.036 to +0.065 | $+1028.71 | PASSES |
| Edge (model beats the ask by 3c+) | 2981 | 14.8% | 11.8% | +0.030 | +0.021 to +0.039 | $+896.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3547, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3546, bias $-4.44, sd $37.32 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4173 | 2102 | 55% | 57% |
| 60%-70% | 3695 | 2236 | 65% | 71% |
| 70%-80% | 3020 | 2019 | 75% | 82% |
| 80%-90% | 6019 | 2668 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3530 | 16738 | 0.1543 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3578 (3530 with decision logging, v16+)
- Markets with a signal: 1141
- Alerts attempted: 529 · delivered: 522 · delivery failed: 7
- Simulated fills (quote available, size not verified): 139
- Expired alerts: 383 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 455 markets, would have won 309, +413.11 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 481/522 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3657 · valid comparisons: 3372
- Missing/untrusted: 71 sampling gaps (>6s hole or <20 samples), 182 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.84, typical gap $8.30, worst $359.05
- Coinbase would have named the wrong winner: 90/3372 (2.7%)
- Rounds settling within $10 of the target: 350, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 877, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1550, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 521 (goal: 300)
- Simulated paper trades: 139 · no-trade (expired/unconfirmed): 382
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/139 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -163.20 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 529
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 240/521 | 281 | 0 | +240.69 |
| 10s | 225/521 | 296 | 0 | +189.85 |
| 20s | 190/521 | 331 | 0 | +12.84 |
| 30s | 139/521 | 382 | 0 | -163.20 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 333 · loops: 549369 · loops over 5s: 28 (0.01%)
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
