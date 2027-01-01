---
polybot_auto: true
updated: 2027-01-01 19:05 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-01 19:05 UTC | 48620 checkpoints logged | 42656 graded | 9870 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9822 settled rounds observed · 1277 alerts (1240 delivered) · **327 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 197/9384 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 966
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1567 on 9822 rounds -> model sharper
3. **Simulated profit after fees:** -324.28 on 327 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.28 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 327 trades at the live 0.11 coefficient -352.07 · zero fee -148.47. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 652/1240 · 10s 570/1240 · 20s 434/1240 · 30s 327/1240
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 942 runs, stalls over 5s 99/1554010 loops, longest BTC price gap 1162.7s · checks with no market quote 5854/48348 (book fallback used 15223) · bad close samples 203 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 327/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 327/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 756/1239 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 327 tickets at every delay (right 138/327): 5s -411.93 · 10s -421.77 · 20s -410.10 · 30s -324.28. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 325, of which right 218/325. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7530 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7482 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+461.62 | NO EDGE |
| Lean (bet the side BTC is on now) | 7493 | 68.0% | 67.5% | +0.004 | -0.006 to +0.015 | $+329.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3689 | 45.1% | 38.6% | +0.064 | +0.050 to +0.079 | $+2373.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1474 | 63.8% | 50.8% | +0.131 | +0.107 to +0.155 | $+1928.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2095 -> **model is sharper**

## 3:30 left (8061 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7996 | 65.8% | 64.1% | +0.016 | +0.007 to +0.026 | $+1291.44 | PASSES |
| Lean (bet the side BTC is on now) | 8012 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+706.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4537 | 38.3% | 33.4% | +0.049 | +0.036 to +0.061 | $+2201.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 920 | 62.6% | 50.9% | +0.117 | +0.087 to +0.148 | $+1077.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (8322 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8221 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1966.79 | PASSES |
| Lean (bet the side BTC is on now) | 8236 | 75.7% | 74.8% | +0.008 | -0.000 to +0.017 | $+696.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5142 | 32.3% | 28.5% | +0.037 | +0.027 to +0.048 | $+1927.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1684 -> **model is sharper**

## 2:00 left (9352 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8778 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2154.59 | PASSES |
| Lean (bet the side BTC is on now) | 8653 | 81.6% | 79.5% | +0.020 | +0.013 to +0.028 | $+1756.36 | PASSES |
| Edge (model beats the ask by 3c+) | 7002 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1614.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 279 | 90.0% | 72.2% | +0.178 | +0.142 to +0.214 | $+496.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1309 -> **model is sharper**

## 1:00 left (9391 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7112 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2189.92 | PASSES |
| Lean (bet the side BTC is on now) | 5967 | 86.5% | 81.4% | +0.051 | +0.043 to +0.059 | $+3037.32 | PASSES |
| Edge (model beats the ask by 3c+) | 8282 | 14.6% | 12.0% | +0.027 | +0.021 to +0.032 | $+2207.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0845 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9836, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9834, bias $-1.47, sd $30.89 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10376 | 5360 | 55% | 57% |
| 60%-70% | 9407 | 5784 | 65% | 71% |
| 70%-80% | 7588 | 5228 | 75% | 83% |
| 80%-90% | 15274 | 7199 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9822 | 42476 | 0.1533 | 0.1567 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9870 (9822 with decision logging, v16+)
- Markets with a signal: 2720
- Alerts attempted: 1277 · delivered: 1240 · delivery failed: 37
- Simulated fills (quote available, size not verified): 327
- Expired alerts: 913 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1087 markets, would have won 756, +1077.54 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 469 markets, would have won 375, +1259.36 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1182/1240 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10350 · valid comparisons: 9384
- Missing/untrusted: 203 sampling gaps (>6s hole or <20 samples), 725 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $14.08, worst $559.71
- Coinbase would have named the wrong winner: 197/9384 (2.1%)
- Rounds settling within $10 of the target: 1245, wrong winner 182 (15%)
- Rounds settling within $25 of the target: 2966, wrong winner 193 (7%)
- Rounds settling within $50 of the target: 5091, wrong winner 193 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1239 (goal: 300)
- Simulated paper trades: 327 · no-trade (expired/unconfirmed): 912
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 138/327 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -324.28 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1277
- Coinbase trade -> we received it: median 1009 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 652/1239 | 587 | 0 | +727.22 |
| 10s | 570/1239 | 669 | 0 | +532.71 |
| 20s | 434/1239 | 805 | 0 | +37.40 |
| 30s | 327/1239 | 912 | 0 | -324.28 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 942 · loops: 1554010 · loops over 5s: 99 (0.01%)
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
