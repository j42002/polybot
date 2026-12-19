---
polybot_auto: true
updated: 2026-12-19 06:06 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 05:16 UTC | 31137 checkpoints logged | 29062 graded | 6333 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6285 settled rounds observed · 841 alerts (825 delivered) · **217 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6002 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 600
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 6285 rounds -> model sharper
3. **Simulated profit after fees:** -194.41 on 217 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.68
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 217 trades at the live 0.11 coefficient -213.13 · zero fee -75.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 411/825 · 10s 371/825 · 20s 311/825 · 30s 217/825
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 601 runs, stalls over 5s 60/991488 loops, longest BTC price gap 21.8s · checks with no market quote 1964/30865 (book fallback used 11077) · bad close samples 126 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 217/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 217/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 509/824 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 217 tickets at every delay (right 93/217): 5s -262.43 · 10s -270.00 · 20s -263.54 · 30s -194.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 194, of which right 136/194. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5433 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5393 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+186.78 | NO EDGE |
| Lean (bet the side BTC is on now) | 5396 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+109.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2657 | 44.1% | 37.9% | +0.062 | +0.046 to +0.079 | $+1659.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1014 | 63.7% | 50.6% | +0.131 | +0.102 to +0.160 | $+1328.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2091 -> **model is sharper**

## 3:30 left (5736 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5683 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+734.48 | PASSES |
| Lean (bet the side BTC is on now) | 5689 | 72.7% | 72.1% | +0.007 | -0.004 to +0.018 | $+389.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3246 | 37.0% | 32.4% | +0.045 | +0.031 to +0.060 | $+1472.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 611 | 63.2% | 51.0% | +0.122 | +0.085 to +0.159 | $+743.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1877 -> **model is sharper**

## 3:00 left (5824 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5743 | 66.2% | 63.7% | +0.026 | +0.015 to +0.036 | $+1472.42 | PASSES |
| Lean (bet the side BTC is on now) | 5751 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+283.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3652 | 31.6% | 27.8% | +0.038 | +0.025 to +0.051 | $+1385.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 210 | 84.3% | 72.3% | +0.120 | +0.070 to +0.169 | $+251.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1680 -> **model is sharper**

## 2:00 left (6065 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5663 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1324.23 | PASSES |
| Lean (bet the side BTC is on now) | 5571 | 82.6% | 80.3% | +0.023 | +0.013 to +0.032 | $+1273.01 | PASSES |
| Edge (model beats the ask by 3c+) | 4544 | 21.3% | 19.4% | +0.019 | +0.009 to +0.028 | $+846.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 164 | 92.1% | 72.9% | +0.192 | +0.149 to +0.234 | $+314.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1277 -> **model is sharper**

## 1:00 left (6004 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4475 | 49.3% | 46.4% | +0.029 | +0.020 to +0.038 | $+1291.79 | PASSES |
| Lean (bet the side BTC is on now) | 3712 | 86.9% | 81.9% | +0.050 | +0.039 to +0.060 | $+1849.77 | PASSES |
| Edge (model beats the ask by 3c+) | 5290 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1585.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6299, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6298, bias $-2.47, sd $31.89 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7036 | 3607 | 55% | 58% |
| 60%-70% | 6505 | 3938 | 65% | 70% |
| 70%-80% | 5181 | 3518 | 75% | 83% |
| 80%-90% | 10329 | 4734 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6285 | 28882 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6333 (6285 with decision logging, v16+)
- Markets with a signal: 1825
- Alerts attempted: 841 · delivered: 825 · delivery failed: 16
- Simulated fills (quote available, size not verified): 217
- Expired alerts: 608 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 757 markets, would have won 521, +729.53 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 317 markets, would have won 254, +864.31 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 774/825 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6602 · valid comparisons: 6002
- Missing/untrusted: 126 sampling gaps (>6s hole or <20 samples), 436 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.67, typical gap $7.04, worst $359.05
- Coinbase would have named the wrong winner: 127/6002 (2.1%)
- Rounds settling within $10 of the target: 670, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1655, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2939, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 824 (goal: 300)
- Simulated paper trades: 217 · no-trade (expired/unconfirmed): 607
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/217 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -194.41 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 841
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 411/824 | 413 | 0 | +587.10 |
| 10s | 371/824 | 453 | 0 | +477.87 |
| 20s | 311/824 | 513 | 0 | +167.71 |
| 30s | 217/824 | 607 | 0 | -194.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 601 · loops: 991488 · loops over 5s: 60 (0.01%)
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
