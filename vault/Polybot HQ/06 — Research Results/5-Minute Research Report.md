---
polybot_auto: true
updated: 2027-01-01 11:28 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-01 11:28 UTC | 48200 checkpoints logged | 42314 graded | 9786 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9738 settled rounds observed · 1266 alerts (1229 delivered) · **324 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 196/9302 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 960
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1568 on 9738 rounds -> model sharper
3. **Simulated profit after fees:** -364.87 on 324 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.16
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 324 trades at the live 0.11 coefficient -392.40 · zero fee -190.72. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 645/1229 · 10s 565/1229 · 20s 431/1229 · 30s 324/1229
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 934 runs, stalls over 5s 99/1540810 loops, longest BTC price gap 1162.7s · checks with no market quote 5777/47928 (book fallback used 15115) · bad close samples 202 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 324/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 324/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 747/1228 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 324 tickets at every delay (right 135/324): 5s -455.45 · 10s -465.29 · 20s -452.06 · 30s -364.87. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 321, of which right 215/321. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7475 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7427 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+461.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 7438 | 67.9% | 67.5% | +0.004 | -0.007 to +0.014 | $+283.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3661 | 45.1% | 38.7% | +0.065 | +0.050 to +0.079 | $+2367.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1465 | 63.8% | 50.7% | +0.131 | +0.107 to +0.155 | $+1915.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2097 -> **model is sharper**

## 3:30 left (8001 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7936 | 65.7% | 64.1% | +0.016 | +0.006 to +0.026 | $+1270.21 | PASSES |
| Lean (bet the side BTC is on now) | 7952 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+683.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4494 | 38.3% | 33.5% | +0.048 | +0.036 to +0.061 | $+2166.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 914 | 62.5% | 50.9% | +0.115 | +0.085 to +0.146 | $+1054.63 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (8257 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8156 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1972.59 | PASSES |
| Lean (bet the side BTC is on now) | 8171 | 75.7% | 74.8% | +0.008 | -0.001 to +0.017 | $+675.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5092 | 32.3% | 28.6% | +0.038 | +0.027 to +0.049 | $+1932.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1686 -> **model is sharper**

## 2:00 left (9271 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8698 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2148.87 | PASSES |
| Lean (bet the side BTC is on now) | 8574 | 81.6% | 79.6% | +0.020 | +0.013 to +0.028 | $+1743.82 | PASSES |
| Edge (model beats the ask by 3c+) | 6927 | 22.5% | 20.2% | +0.024 | +0.016 to +0.032 | $+1636.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 276 | 90.2% | 72.2% | +0.180 | +0.145 to +0.216 | $+497.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (9310 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7048 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2191.91 | PASSES |
| Lean (bet the side BTC is on now) | 5915 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+3029.98 | PASSES |
| Edge (model beats the ask by 3c+) | 8207 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2233.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9752, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9750, bias $-1.45, sd $30.98 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10292 | 5317 | 55% | 57% |
| 60%-70% | 9321 | 5732 | 65% | 71% |
| 70%-80% | 7519 | 5189 | 75% | 83% |
| 80%-90% | 15171 | 7142 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9738 | 42134 | 0.1533 | 0.1568 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9786 (9738 with decision logging, v16+)
- Markets with a signal: 2703
- Alerts attempted: 1266 · delivered: 1229 · delivery failed: 37
- Simulated fills (quote available, size not verified): 324
- Expired alerts: 905 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1085 markets, would have won 755, +1078.87 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 465 markets, would have won 373, +1261.13 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1171/1229 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10262 · valid comparisons: 9302
- Missing/untrusted: 202 sampling gaps (>6s hole or <20 samples), 720 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.71, typical gap $14.14, worst $559.71
- Coinbase would have named the wrong winner: 196/9302 (2.1%)
- Rounds settling within $10 of the target: 1229, wrong winner 181 (15%)
- Rounds settling within $25 of the target: 2926, wrong winner 192 (7%)
- Rounds settling within $50 of the target: 5026, wrong winner 192 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1228 (goal: 300)
- Simulated paper trades: 324 · no-trade (expired/unconfirmed): 904
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 135/324 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -364.87 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1266
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 645/1228 | 583 | 0 | +672.36 |
| 10s | 565/1228 | 663 | 0 | +492.04 |
| 20s | 431/1228 | 797 | 0 | -4.56 |
| 30s | 324/1228 | 904 | 0 | -364.87 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 934 · loops: 1540810 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
