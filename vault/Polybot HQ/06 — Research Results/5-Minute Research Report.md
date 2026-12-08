---
polybot_auto: true
updated: 2026-12-08 19:54 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-08 19:41 UTC | 17825 checkpoints logged | 17175 graded | 3632 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3584 settled rounds observed · 534 alerts (527 delivered) · **141 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3423 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 289
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1582 on 3584 rounds -> model sharper
3. **Simulated profit after fees:** -184.34 on 141 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.25 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 141 trades at the live 0.11 coefficient -196.46 · zero fee -107.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 245/527 · 10s 229/527 · 20s 193/527 · 30s 141/527
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 338 runs, stalls over 5s 32/557612 loops, longest BTC price gap 21.8s · checks with no market quote 536/17553 (book fallback used 6747) · bad close samples 72 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 141/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 141/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 317/526 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 141 tickets at every delay (right 58/141): 5s -218.64 · 10s -223.70 · 20s -208.40 · 30s -184.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 104, of which right 73/104. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3278 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3241 | 66.5% | 65.5% | +0.010 | -0.006 to +0.026 | $+321.78 | NO EDGE |
| Lean (bet the side BTC is on now) | 3244 | 67.8% | 67.7% | +0.002 | -0.014 to +0.018 | $+60.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1656 | 45.1% | 38.3% | +0.068 | +0.047 to +0.090 | $+1128.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 664 | 62.8% | 50.5% | +0.123 | +0.087 to +0.159 | $+816.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2114 -> **model is sharper**

## 3:30 left (3474 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3426 | 66.5% | 64.5% | +0.019 | +0.005 to +0.034 | $+665.59 | PASSES |
| Lean (bet the side BTC is on now) | 3432 | 72.8% | 71.8% | +0.011 | -0.004 to +0.025 | $+371.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1999 | 37.5% | 32.9% | +0.046 | +0.027 to +0.064 | $+912.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 380 | 62.6% | 51.4% | +0.112 | +0.065 to +0.159 | $+426.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1868 -> **model is sharper**

## 3:00 left (3496 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3432 | 67.0% | 64.0% | +0.030 | +0.017 to +0.044 | $+1033.18 | PASSES |
| Lean (bet the side BTC is on now) | 3436 | 75.7% | 75.4% | +0.003 | -0.010 to +0.017 | $+113.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2217 | 31.6% | 28.0% | +0.035 | +0.019 to +0.052 | $+781.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 87.7% | 72.1% | +0.156 | +0.100 to +0.212 | $+215.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1669 -> **model is sharper**

## 2:00 left (3489 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3217 | 60.9% | 59.2% | +0.018 | +0.005 to +0.030 | $+568.21 | PASSES |
| Lean (bet the side BTC is on now) | 3154 | 82.2% | 80.2% | +0.020 | +0.007 to +0.033 | $+627.40 | PASSES |
| Edge (model beats the ask by 3c+) | 2631 | 20.8% | 19.3% | +0.015 | +0.002 to +0.027 | $+389.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 89.8% | 72.9% | +0.169 | +0.104 to +0.233 | $+148.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1272 -> **market is sharper**

## 1:00 left (3438 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2520 | 49.5% | 46.2% | +0.033 | +0.021 to +0.045 | $+826.19 | PASSES |
| Lean (bet the side BTC is on now) | 2061 | 86.4% | 81.4% | +0.050 | +0.036 to +0.065 | $+1039.50 | PASSES |
| Edge (model beats the ask by 3c+) | 3026 | 14.7% | 11.7% | +0.029 | +0.021 to +0.038 | $+892.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0878 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3601, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3600, bias $-4.42, sd $37.17 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4244 | 2141 | 55% | 57% |
| 60%-70% | 3767 | 2278 | 65% | 71% |
| 70%-80% | 3069 | 2052 | 75% | 82% |
| 80%-90% | 6084 | 2707 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3584 | 16995 | 0.1546 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3632 (3584 with decision logging, v16+)
- Markets with a signal: 1152
- Alerts attempted: 534 · delivered: 527 · delivery failed: 7
- Simulated fills (quote available, size not verified): 141
- Expired alerts: 386 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 461 markets, would have won 313, +413.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 486/527 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3712 · valid comparisons: 3423
- Missing/untrusted: 72 sampling gaps (>6s hole or <20 samples), 185 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.78, typical gap $8.26, worst $359.05
- Coinbase would have named the wrong winner: 90/3423 (2.6%)
- Rounds settling within $10 of the target: 353, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 886, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1569, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 526 (goal: 300)
- Simulated paper trades: 141 · no-trade (expired/unconfirmed): 385
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/141 = 41% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -184.34 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 534
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 245/526 | 281 | 0 | +223.65 |
| 10s | 229/526 | 297 | 0 | +165.67 |
| 20s | 193/526 | 333 | 0 | -0.87 |
| 30s | 141/526 | 385 | 0 | -184.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 338 · loops: 557612 · loops over 5s: 32 (0.01%)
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
