---
polybot_auto: true
updated: 2026-12-18 21:40 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-18 21:40 UTC | 30722 checkpoints logged | 28761 graded | 6250 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6202 settled rounds observed · 837 alerts (821 delivered) · **216 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5922 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 593
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1576 on 6202 rounds -> model sharper
3. **Simulated profit after fees:** -183.79 on 216 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.43 to +0.73
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 216 trades at the live 0.11 coefficient -202.42 · zero fee -65.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 409/821 · 10s 369/821 · 20s 310/821 · 30s 216/821
5. **Max drawdown:** -246.35
6. **Loop health and missing data:** 593 runs, stalls over 5s 59/978291 loops, longest BTC price gap 21.8s · checks with no market quote 1851/30450 (book fallback used 11024) · bad close samples 125 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 216/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 216/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 506/820 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 216 tickets at every delay (right 93/216): 5s -251.81 · 10s -259.38 · 20s -252.92 · 30s -183.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 193, of which right 135/193. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5391 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5351 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+171.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 5354 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+107.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2633 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1658.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1002 | 63.8% | 50.6% | +0.131 | +0.102 to +0.161 | $+1317.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2090 -> **model is sharper**

## 3:30 left (5689 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5636 | 66.0% | 64.6% | +0.013 | +0.002 to +0.025 | $+759.04 | PASSES |
| Lean (bet the side BTC is on now) | 5642 | 72.7% | 72.1% | +0.007 | -0.005 to +0.018 | $+368.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3223 | 37.0% | 32.4% | +0.045 | +0.031 to +0.060 | $+1457.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 608 | 63.0% | 51.0% | +0.120 | +0.083 to +0.157 | $+729.71 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1877 -> **model is sharper**

## 3:00 left (5774 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5693 | 66.2% | 63.7% | +0.026 | +0.015 to +0.036 | $+1453.19 | PASSES |
| Lean (bet the side BTC is on now) | 5701 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+246.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3617 | 31.6% | 27.8% | +0.038 | +0.025 to +0.051 | $+1372.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 209 | 84.2% | 72.3% | +0.119 | +0.069 to +0.169 | $+248.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1681 -> **model is sharper**

## 2:00 left (5983 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5585 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1311.44 | PASSES |
| Lean (bet the side BTC is on now) | 5495 | 82.5% | 80.2% | +0.022 | +0.013 to +0.032 | $+1233.13 | PASSES |
| Edge (model beats the ask by 3c+) | 4482 | 21.3% | 19.4% | +0.019 | +0.009 to +0.029 | $+855.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 91.8% | 72.9% | +0.190 | +0.146 to +0.233 | $+301.48 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1280 -> **model is sharper**

## 1:00 left (5924 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4411 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1265.54 | PASSES |
| Lean (bet the side BTC is on now) | 3660 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1786.68 | PASSES |
| Edge (model beats the ask by 3c+) | 5218 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1566.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6216, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6215, bias $-2.54, sd $31.83 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6968 | 3568 | 55% | 57% |
| 60%-70% | 6451 | 3902 | 65% | 70% |
| 70%-80% | 5129 | 3476 | 75% | 83% |
| 80%-90% | 10202 | 4669 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6202 | 28581 | 0.1539 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6250 (6202 with decision logging, v16+)
- Markets with a signal: 1805
- Alerts attempted: 837 · delivered: 821 · delivery failed: 16
- Simulated fills (quote available, size not verified): 216
- Expired alerts: 605 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 744 markets, would have won 511, +709.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 314 markets, would have won 252, +856.69 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 770/821 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6515 · valid comparisons: 5922
- Missing/untrusted: 125 sampling gaps (>6s hole or <20 samples), 430 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.68, typical gap $7.08, worst $359.05
- Coinbase would have named the wrong winner: 127/5922 (2.1%)
- Rounds settling within $10 of the target: 664, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1635, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2894, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 820 (goal: 300)
- Simulated paper trades: 216 · no-trade (expired/unconfirmed): 604
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/216 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -183.79 at $10 a trade · max drawdown: -246.35

## Ticket speed (measured, not assumed)

- Tickets: 837
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 409/820 | 411 | 0 | +592.89 |
| 10s | 369/820 | 451 | 0 | +483.66 |
| 20s | 310/820 | 510 | 0 | +178.33 |
| 30s | 216/820 | 604 | 0 | -183.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 593 · loops: 978291 · loops over 5s: 59 (0.01%)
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
