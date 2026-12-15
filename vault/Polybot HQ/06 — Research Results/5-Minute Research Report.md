---
polybot_auto: true
updated: 2026-12-15 23:48 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-15 23:24 UTC | 27066 checkpoints logged | 25756 graded | 5504 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5456 settled rounds observed · 767 alerts (752 delivered) · **196 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5213 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 490
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1582 on 5456 rounds -> model sharper
3. **Simulated profit after fees:** -125.73 on 196 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.29 to +1.00
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 196 trades at the live 0.11 coefficient -142.55 · zero fee -19.27. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 368/752 · 10s 336/752 · 20s 287/752 · 30s 196/752
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 519 runs, stalls over 5s 50/856210 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26794 (book fallback used 10142) · bad close samples 109 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 196/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 196/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 463/751 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 196 tickets at every delay (right 87/196): 5s -181.91 · 10s -188.10 · 20s -181.69 · 30s -125.73. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 172, of which right 121/172. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4900 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4860 | 66.2% | 65.6% | +0.005 | -0.008 to +0.018 | $+259.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 4863 | 67.9% | 67.9% | +0.000 | -0.012 to +0.013 | $+21.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2410 | 44.7% | 38.0% | +0.067 | +0.049 to +0.085 | $+1611.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 924 | 64.0% | 50.6% | +0.133 | +0.103 to +0.164 | $+1230.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2100 -> **model is sharper**

## 3:30 left (5165 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5113 | 66.4% | 64.6% | +0.018 | +0.007 to +0.030 | $+940.04 | PASSES |
| Lean (bet the side BTC is on now) | 5119 | 72.7% | 72.0% | +0.007 | -0.005 to +0.019 | $+364.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2934 | 37.1% | 32.5% | +0.046 | +0.030 to +0.061 | $+1339.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 557 | 62.8% | 51.4% | +0.115 | +0.076 to +0.154 | $+638.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1877 -> **model is sharper**

## 3:00 left (5218 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5140 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1432.56 | PASSES |
| Lean (bet the side BTC is on now) | 5147 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+266.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3289 | 32.0% | 28.0% | +0.041 | +0.027 to +0.054 | $+1336.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1685 -> **model is sharper**

## 2:00 left (5259 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4901 | 61.7% | 59.7% | +0.021 | +0.011 to +0.031 | $+1022.51 | PASSES |
| Lean (bet the side BTC is on now) | 4820 | 82.5% | 80.2% | +0.022 | +0.012 to +0.033 | $+1076.64 | PASSES |
| Edge (model beats the ask by 3c+) | 3921 | 21.0% | 19.3% | +0.017 | +0.006 to +0.027 | $+654.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 137 | 92.0% | 73.1% | +0.189 | +0.142 to +0.235 | $+258.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1273 -> **market is sharper**

## 1:00 left (5214 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3871 | 49.4% | 46.4% | +0.030 | +0.020 to +0.039 | $+1143.04 | PASSES |
| Lean (bet the side BTC is on now) | 3205 | 86.8% | 81.8% | +0.050 | +0.038 to +0.061 | $+1586.48 | PASSES |
| Edge (model beats the ask by 3c+) | 4595 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1368.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5470, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5469, bias $-2.78, sd $32.76 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6310 | 3211 | 55% | 57% |
| 60%-70% | 5794 | 3483 | 65% | 70% |
| 70%-80% | 4611 | 3110 | 75% | 83% |
| 80%-90% | 9030 | 4109 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5456 | 25576 | 0.1545 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5504 (5456 with decision logging, v16+)
- Markets with a signal: 1645
- Alerts attempted: 767 · delivered: 752 · delivery failed: 15
- Simulated fills (quote available, size not verified): 196
- Expired alerts: 556 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 668 markets, would have won 454, +603.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 290 markets, would have won 234, +807.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 701/752 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5703 · valid comparisons: 5213
- Missing/untrusted: 109 sampling gaps (>6s hole or <20 samples), 343 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.79, typical gap $7.47, worst $359.05
- Coinbase would have named the wrong winner: 120/5213 (2.3%)
- Rounds settling within $10 of the target: 584, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1431, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2542, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 751 (goal: 300)
- Simulated paper trades: 196 · no-trade (expired/unconfirmed): 555
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 87/196 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -125.73 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 767
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 368/751 | 383 | 0 | +593.88 |
| 10s | 336/751 | 415 | 0 | +527.03 |
| 20s | 287/751 | 464 | 0 | +260.65 |
| 30s | 196/751 | 555 | 0 | -125.73 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 519 · loops: 856210 · loops over 5s: 50 (0.01%)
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
