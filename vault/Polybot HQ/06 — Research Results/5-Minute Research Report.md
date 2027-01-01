---
polybot_auto: true
updated: 2027-01-01 17:42 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-01 17:10 UTC | 48515 checkpoints logged | 42578 graded | 9849 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9801 settled rounds observed · 1275 alerts (1238 delivered) · **326 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 197/9363 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 965
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1566 on 9801 rounds -> model sharper
3. **Simulated profit after fees:** -339.34 on 326 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.33 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 326 trades at the live 0.11 coefficient -367.04 · zero fee -164.11. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 651/1238 · 10s 569/1238 · 20s 433/1238 · 30s 326/1238
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 940 runs, stalls over 5s 99/1550710 loops, longest BTC price gap 1162.7s · checks with no market quote 5823/48243 (book fallback used 15207) · bad close samples 203 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 326/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 326/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 754/1237 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 326 tickets at every delay (right 137/326): 5s -428.36 · 10s -438.20 · 20s -426.53 · 30s -339.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 325, of which right 218/325. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7519 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7471 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+471.15 | NO EDGE |
| Lean (bet the side BTC is on now) | 7482 | 68.0% | 67.5% | +0.005 | -0.006 to +0.015 | $+341.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3683 | 45.1% | 38.6% | +0.065 | +0.050 to +0.079 | $+2376.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1472 | 63.9% | 50.8% | +0.132 | +0.108 to +0.156 | $+1937.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (8050 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7985 | 65.7% | 64.1% | +0.016 | +0.006 to +0.025 | $+1267.05 | PASSES |
| Lean (bet the side BTC is on now) | 8001 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+696.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4529 | 38.3% | 33.4% | +0.048 | +0.036 to +0.061 | $+2190.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 918 | 62.5% | 50.9% | +0.116 | +0.086 to +0.147 | $+1065.71 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (8308 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8207 | 65.9% | 63.4% | +0.024 | +0.015 to +0.033 | $+1978.67 | PASSES |
| Lean (bet the side BTC is on now) | 8222 | 75.7% | 74.8% | +0.009 | -0.000 to +0.017 | $+699.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5132 | 32.3% | 28.5% | +0.037 | +0.027 to +0.048 | $+1923.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1683 -> **model is sharper**

## 2:00 left (9331 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8757 | 61.6% | 59.2% | +0.024 | +0.017 to +0.032 | $+2137.11 | PASSES |
| Lean (bet the side BTC is on now) | 8632 | 81.6% | 79.6% | +0.020 | +0.013 to +0.028 | $+1753.57 | PASSES |
| Edge (model beats the ask by 3c+) | 6983 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1626.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 278 | 90.3% | 72.2% | +0.181 | +0.146 to +0.216 | $+503.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1308 -> **model is sharper**

## 1:00 left (9370 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7092 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2187.44 | PASSES |
| Lean (bet the side BTC is on now) | 5951 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+3043.08 | PASSES |
| Edge (model beats the ask by 3c+) | 8264 | 14.6% | 12.0% | +0.027 | +0.021 to +0.032 | $+2209.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9815, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9813, bias $-1.46, sd $30.91 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10347 | 5345 | 55% | 57% |
| 60%-70% | 9388 | 5771 | 65% | 71% |
| 70%-80% | 7575 | 5218 | 75% | 83% |
| 80%-90% | 15257 | 7189 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9801 | 42398 | 0.1532 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9849 (9801 with decision logging, v16+)
- Markets with a signal: 2715
- Alerts attempted: 1275 · delivered: 1238 · delivery failed: 37
- Simulated fills (quote available, size not verified): 326
- Expired alerts: 912 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1086 markets, would have won 756, +1081.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 467 markets, would have won 375, +1270.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1180/1238 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10328 · valid comparisons: 9363
- Missing/untrusted: 203 sampling gaps (>6s hole or <20 samples), 724 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $14.10, worst $559.71
- Coinbase would have named the wrong winner: 197/9363 (2.1%)
- Rounds settling within $10 of the target: 1238, wrong winner 182 (15%)
- Rounds settling within $25 of the target: 2951, wrong winner 193 (7%)
- Rounds settling within $50 of the target: 5072, wrong winner 193 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1237 (goal: 300)
- Simulated paper trades: 326 · no-trade (expired/unconfirmed): 911
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 137/326 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -339.34 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1275
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 651/1237 | 586 | 0 | +710.79 |
| 10s | 569/1237 | 668 | 0 | +516.28 |
| 20s | 433/1237 | 804 | 0 | +20.97 |
| 30s | 326/1237 | 911 | 0 | -339.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 940 · loops: 1550710 · loops over 5s: 99 (0.01%)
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
