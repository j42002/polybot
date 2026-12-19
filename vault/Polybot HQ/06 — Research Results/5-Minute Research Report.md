---
polybot_auto: true
updated: 2026-12-19 01:51 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 01:28 UTC | 30930 checkpoints logged | 28916 graded | 6293 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6245 settled rounds observed · 840 alerts (824 delivered) · **217 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5962 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 597
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1576 on 6245 rounds -> model sharper
3. **Simulated profit after fees:** -194.41 on 217 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.68
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 217 trades at the live 0.11 coefficient -213.13 · zero fee -75.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 410/824 · 10s 370/824 · 20s 311/824 · 30s 217/824
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 597 runs, stalls over 5s 59/984891 loops, longest BTC price gap 21.8s · checks with no market quote 1905/30658 (book fallback used 11054) · bad close samples 126 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 217/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 217/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 508/823 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 217 tickets at every delay (right 93/217): 5s -262.43 · 10s -270.00 · 20s -263.54 · 30s -194.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5412 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5372 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+150.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 5375 | 68.0% | 67.9% | +0.002 | -0.011 to +0.014 | $+82.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2647 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1656.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1009 | 63.6% | 50.6% | +0.130 | +0.101 to +0.159 | $+1315.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2092 -> **model is sharper**

## 3:30 left (5714 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5661 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+729.48 | PASSES |
| Lean (bet the side BTC is on now) | 5667 | 72.7% | 72.0% | +0.007 | -0.005 to +0.018 | $+370.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3237 | 36.9% | 32.4% | +0.045 | +0.031 to +0.060 | $+1461.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 610 | 63.1% | 51.0% | +0.121 | +0.084 to +0.159 | $+740.54 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1878 -> **model is sharper**

## 3:00 left (5800 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5719 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1449.25 | PASSES |
| Lean (bet the side BTC is on now) | 5727 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+266.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3637 | 31.6% | 27.8% | +0.038 | +0.025 to +0.050 | $+1368.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 209 | 84.2% | 72.3% | +0.119 | +0.069 to +0.169 | $+248.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1681 -> **model is sharper**

## 2:00 left (6025 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5623 | 61.9% | 59.6% | +0.023 | +0.014 to +0.033 | $+1321.25 | PASSES |
| Lean (bet the side BTC is on now) | 5533 | 82.5% | 80.2% | +0.022 | +0.013 to +0.032 | $+1237.68 | PASSES |
| Edge (model beats the ask by 3c+) | 4510 | 21.3% | 19.4% | +0.019 | +0.010 to +0.029 | $+870.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 161 | 91.9% | 72.9% | +0.190 | +0.147 to +0.233 | $+306.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1280 -> **model is sharper**

## 1:00 left (5965 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4440 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1289.95 | PASSES |
| Lean (bet the side BTC is on now) | 3685 | 86.8% | 81.9% | +0.050 | +0.039 to +0.060 | $+1828.09 | PASSES |
| Edge (model beats the ask by 3c+) | 5254 | 14.8% | 11.8% | +0.030 | +0.024 to +0.037 | $+1601.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6259, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6258, bias $-2.51, sd $31.94 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7006 | 3589 | 55% | 57% |
| 60%-70% | 6479 | 3920 | 65% | 70% |
| 70%-80% | 5157 | 3500 | 75% | 83% |
| 80%-90% | 10263 | 4701 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6245 | 28736 | 0.1539 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6293 (6245 with decision logging, v16+)
- Markets with a signal: 1816
- Alerts attempted: 840 · delivered: 824 · delivery failed: 16
- Simulated fills (quote available, size not verified): 217
- Expired alerts: 607 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 749 markets, would have won 514, +708.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 317 markets, would have won 254, +864.31 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 773/824 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6559 · valid comparisons: 5962
- Missing/untrusted: 126 sampling gaps (>6s hole or <20 samples), 433 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.68, typical gap $7.06, worst $359.05
- Coinbase would have named the wrong winner: 127/5962 (2.1%)
- Rounds settling within $10 of the target: 666, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1643, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2913, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 823 (goal: 300)
- Simulated paper trades: 217 · no-trade (expired/unconfirmed): 606
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/217 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -194.41 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 840
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 410/823 | 413 | 0 | +582.27 |
| 10s | 370/823 | 453 | 0 | +473.04 |
| 20s | 311/823 | 512 | 0 | +167.71 |
| 30s | 217/823 | 606 | 0 | -194.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 597 · loops: 984891 · loops over 5s: 59 (0.01%)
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
