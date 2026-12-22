---
polybot_auto: true
updated: 2026-12-22 10:45 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 09:54 UTC | 35212 checkpoints logged | 32373 graded | 7160 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7112 settled rounds observed · 957 alerts (938 delivered) · **246 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6788 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 694
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1577 on 7112 rounds -> model sharper
3. **Simulated profit after fees:** -294.81 on 246 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.68 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 246 trades at the live 0.11 coefficient -315.87 · zero fee -161.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 466/938 · 10s 408/938 · 20s 342/938 · 30s 246/938
5. **Max drawdown:** -342.94
6. **Loop health and missing data:** 681 runs, stalls over 5s 66/1123463 loops, longest BTC price gap 1162.7s · checks with no market quote 2730/34940 (book fallback used 12078) · bad close samples 156 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 246/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 246/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 574/937 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 246 tickets at every delay (right 102/246): 5s -389.78 · 10s -396.64 · 20s -382.76 · 30s -294.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 220, of which right 149/220. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5965 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5919 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+307.60 | NO EDGE |
| Lean (bet the side BTC is on now) | 5928 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+187.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2934 | 45.0% | 38.4% | +0.066 | +0.050 to +0.082 | $+1946.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1153 | 63.7% | 50.7% | +0.130 | +0.103 to +0.157 | $+1497.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2097 -> **model is sharper**

## 3:30 left (6312 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6252 | 65.9% | 64.4% | +0.015 | +0.004 to +0.026 | $+943.28 | PASSES |
| Lean (bet the side BTC is on now) | 6265 | 72.6% | 71.8% | +0.008 | -0.003 to +0.019 | $+492.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3573 | 37.7% | 32.9% | +0.047 | +0.034 to +0.061 | $+1691.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 691 | 63.0% | 51.0% | +0.120 | +0.085 to +0.155 | $+828.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1885 -> **model is sharper**

## 3:00 left (6432 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6343 | 66.1% | 63.6% | +0.025 | +0.015 to +0.035 | $+1582.42 | PASSES |
| Lean (bet the side BTC is on now) | 6359 | 75.7% | 75.2% | +0.006 | -0.004 to +0.016 | $+371.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4015 | 32.0% | 28.2% | +0.038 | +0.026 to +0.050 | $+1526.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 233 | 84.5% | 72.2% | +0.123 | +0.076 to +0.170 | $+287.07 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (6870 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6427 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1654.35 | PASSES |
| Lean (bet the side BTC is on now) | 6341 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1433.24 | PASSES |
| Edge (model beats the ask by 3c+) | 5131 | 22.0% | 19.9% | +0.021 | +0.012 to +0.030 | $+1066.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 200 | 91.0% | 72.5% | +0.185 | +0.144 to +0.225 | $+369.81 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1295 -> **model is sharper**

## 1:00 left (6794 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5103 | 49.7% | 46.6% | +0.031 | +0.023 to +0.040 | $+1595.34 | PASSES |
| Lean (bet the side BTC is on now) | 4262 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2127.25 | PASSES |
| Edge (model beats the ask by 3c+) | 5979 | 14.9% | 11.9% | +0.030 | +0.024 to +0.037 | $+1795.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7126, bias $-0.01, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7124, bias $-1.41, sd $34.70 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7898 | 4043 | 55% | 57% |
| 60%-70% | 7211 | 4399 | 65% | 70% |
| 70%-80% | 5757 | 3933 | 75% | 83% |
| 80%-90% | 11496 | 5298 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7112 | 32193 | 0.1539 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7160 (7112 with decision logging, v16+)
- Markets with a signal: 2081
- Alerts attempted: 957 · delivered: 938 · delivery failed: 19
- Simulated fills (quote available, size not verified): 246
- Expired alerts: 692 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 842 markets, would have won 579, +791.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 379 markets, would have won 304, +1028.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 886/938 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7482 · valid comparisons: 6788
- Missing/untrusted: 156 sampling gaps (>6s hole or <20 samples), 500 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $16.38, worst $559.71
- Coinbase would have named the wrong winner: 146/6788 (2.2%)
- Rounds settling within $10 of the target: 806, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1979, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3462, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 937 (goal: 300)
- Simulated paper trades: 246 · no-trade (expired/unconfirmed): 691
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/246 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -294.81 at $10 a trade · max drawdown: -342.94

## Ticket speed (measured, not assumed)

- Tickets: 957
- Coinbase trade -> we received it: median 998 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 466/937 | 471 | 0 | +447.79 |
| 10s | 408/937 | 529 | 0 | +331.18 |
| 20s | 342/937 | 595 | 0 | +45.62 |
| 30s | 246/937 | 691 | 0 | -294.81 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 681 · loops: 1123463 · loops over 5s: 66 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
