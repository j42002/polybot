---
polybot_auto: true
updated: 2026-12-03 21:17 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-03 21:07 UTC | 11398 checkpoints logged | 11010 graded | 2323 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2275 settled rounds observed · 353 alerts (347 delivered) · **107 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2204 valid rounds (3.5%) where Coinbase points at the wrong winner · missing 135
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1593 on 2275 rounds -> model sharper
3. **Simulated profit after fees:** -151.63 on 107 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.61 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 107 trades at the live 0.11 coefficient -160.82 · zero fee -93.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 177/347 · 10s 167/347 · 20s 148/347 · 30s 107/347
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 213 runs, stalls over 5s 20/351386 loops, longest BTC price gap 21.8s · checks with no market quote 290/11126 (book fallback used 4589) · bad close samples 45 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 107/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 107/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 205/347 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 107 tickets at every delay (right 44/107): 5s -176.95 · 10s -179.04 · 20s -164.46 · 30s -151.63. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 70, of which right 45/70. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2117 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2105 | 66.6% | 65.7% | +0.008 | -0.011 to +0.028 | $+176.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 2108 | 67.3% | 68.0% | -0.007 | -0.026 to +0.013 | $-137.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1114 | 45.5% | 39.4% | +0.061 | +0.035 to +0.088 | $+684.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 470 | 62.3% | 51.2% | +0.111 | +0.068 to +0.155 | $+522.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2108 -> **model is sharper**

## 3:30 left (2226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2205 | 65.9% | 64.6% | +0.013 | -0.005 to +0.031 | $+282.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 2211 | 72.4% | 72.0% | +0.003 | -0.015 to +0.021 | $+74.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1302 | 36.9% | 33.3% | +0.036 | +0.013 to +0.059 | $+469.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 243 | 58.0% | 51.0% | +0.070 | +0.009 to +0.131 | $+170.83 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1854 vs market 0.1876 -> **model is sharper**

## 3:00 left (2234 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2202 | 67.2% | 64.0% | +0.032 | +0.015 to +0.049 | $+695.91 | PASSES |
| Lean (bet the side BTC is on now) | 2205 | 75.8% | 75.5% | +0.003 | -0.014 to +0.020 | $+62.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1441 | 32.1% | 28.9% | +0.032 | +0.012 to +0.052 | $+460.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1664 -> **model is sharper**

## 2:00 left (2234 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2070 | 60.7% | 59.2% | +0.015 | -0.001 to +0.031 | $+309.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2027 | 81.2% | 80.5% | +0.007 | -0.009 to +0.023 | $+137.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1688 | 21.0% | 19.4% | +0.016 | +0.000 to +0.032 | $+268.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 86.4% | 72.7% | +0.137 | +0.048 to +0.226 | $+80.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1298 -> **market is sharper**

## 1:00 left (2199 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1608 | 48.8% | 45.9% | +0.028 | +0.013 to +0.044 | $+458.04 | PASSES |
| Lean (bet the side BTC is on now) | 1322 | 85.2% | 81.5% | +0.037 | +0.019 to +0.056 | $+490.88 | PASSES |
| Edge (model beats the ask by 3c+) | 1962 | 14.0% | 11.4% | +0.026 | +0.015 to +0.038 | $+516.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0873 vs market 0.0910 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2318, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2317, bias $-5.08, sd $28.37 (set BASIS_SD near 28)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2599 | 1315 | 55% | 56% |
| 60%-70% | 2396 | 1446 | 65% | 70% |
| 70%-80% | 2004 | 1324 | 75% | 80% |
| 80%-90% | 4000 | 1737 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2275 | 10830 | 0.1569 | 0.1593 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2323 (2275 with decision logging, v16+)
- Markets with a signal: 787
- Alerts attempted: 353 · delivered: 347 · delivery failed: 6
- Simulated fills (quote available, size not verified): 107
- Expired alerts: 240 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 314 markets, would have won 204, +168.33 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 162 markets, would have won 125, +396.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 314/347 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2339 · valid comparisons: 2204
- Missing/untrusted: 45 sampling gaps (>6s hole or <20 samples), 82 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.76, typical gap $5.82, worst $109.38
- Coinbase would have named the wrong winner: 77/2204 (3.5%)
- Rounds settling within $10 of the target: 279, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 695, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1192, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 347 (goal: 300)
- Simulated paper trades: 107 · no-trade (expired/unconfirmed): 240
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/107 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -151.63 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 353
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 177/347 | 170 | 0 | +26.92 |
| 10s | 167/347 | 180 | 0 | +2.25 |
| 20s | 148/347 | 199 | 0 | -21.61 |
| 30s | 107/347 | 240 | 0 | -151.63 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 213 · loops: 351386 · loops over 5s: 20 (0.01%)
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
