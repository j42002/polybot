---
polybot_auto: true
updated: 2026-12-04 15:20 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 15:11 UTC | 12341 checkpoints logged | 11893 graded | 2518 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2470 settled rounds observed · 381 alerts (375 delivered) · **112 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 79/2389 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 159
2. **Model vs market accuracy (Brier, lower is better):** model 0.1560 vs market 0.1586 on 2470 rounds -> model sharper
3. **Simulated profit after fees:** -145.32 on 112 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.44 to +0.84
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 112 trades at the live 0.11 coefficient -154.90 · zero fee -84.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 189/375 · 10s 179/375 · 20s 155/375 · 30s 112/375
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 232 runs, stalls over 5s 20/382736 loops, longest BTC price gap 21.8s · checks with no market quote 353/12069 (book fallback used 4915) · bad close samples 50 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 112/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 112/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 222/374 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 112 tickets at every delay (right 47/112): 5s -162.76 · 10s -164.85 · 20s -154.50 · 30s -145.32. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 77, of which right 52/77. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2266 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2254 | 66.7% | 65.7% | +0.010 | -0.009 to +0.029 | $+227.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 2257 | 67.7% | 67.9% | -0.002 | -0.021 to +0.017 | $-37.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1185 | 45.1% | 39.2% | +0.059 | +0.034 to +0.085 | $+702.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 497 | 62.2% | 51.2% | +0.110 | +0.068 to +0.152 | $+547.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2097 -> **model is sharper**

## 3:30 left (2402 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2381 | 65.6% | 64.4% | +0.013 | -0.005 to +0.030 | $+302.42 | NO EDGE |
| Lean (bet the side BTC is on now) | 2387 | 72.6% | 71.9% | +0.007 | -0.010 to +0.025 | $+174.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1404 | 37.4% | 33.3% | +0.040 | +0.018 to +0.063 | $+568.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 263 | 59.3% | 50.9% | +0.084 | +0.026 to +0.143 | $+221.84 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1880 -> **model is sharper**

## 3:00 left (2420 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2388 | 67.2% | 64.0% | +0.032 | +0.016 to +0.048 | $+769.05 | PASSES |
| Lean (bet the side BTC is on now) | 2391 | 76.0% | 75.5% | +0.005 | -0.012 to +0.021 | $+109.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1554 | 31.6% | 28.7% | +0.029 | +0.010 to +0.049 | $+452.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1660 -> **model is sharper**

## 2:00 left (2421 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2242 | 60.8% | 59.5% | +0.013 | -0.002 to +0.028 | $+299.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 2197 | 81.6% | 80.5% | +0.011 | -0.004 to +0.027 | $+248.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1835 | 20.8% | 19.5% | +0.013 | -0.002 to +0.028 | $+233.14 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1287 -> **market is sharper**

## 1:00 left (2384 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1745 | 48.9% | 46.1% | +0.029 | +0.014 to +0.043 | $+500.15 | PASSES |
| Lean (bet the side BTC is on now) | 1432 | 85.8% | 81.3% | +0.044 | +0.027 to +0.062 | $+635.08 | PASSES |
| Edge (model beats the ask by 3c+) | 2125 | 14.4% | 11.5% | +0.028 | +0.017 to +0.039 | $+596.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0854 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2513, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2512, bias $-4.76, sd $30.58 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2813 | 1438 | 55% | 57% |
| 60%-70% | 2600 | 1565 | 65% | 70% |
| 70%-80% | 2158 | 1432 | 75% | 81% |
| 80%-90% | 4311 | 1889 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2470 | 11713 | 0.156 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2518 (2470 with decision logging, v16+)
- Markets with a signal: 842
- Alerts attempted: 381 · delivered: 375 · delivery failed: 6
- Simulated fills (quote available, size not verified): 112
- Expired alerts: 263 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 336 markets, would have won 221, +206.45 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 170 markets, would have won 132, +427.87 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 341/375 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2548 · valid comparisons: 2389
- Missing/untrusted: 50 sampling gaps (>6s hole or <20 samples), 101 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.58, typical gap $5.78, worst $109.38
- Coinbase would have named the wrong winner: 79/2389 (3.3%)
- Rounds settling within $10 of the target: 290, wrong winner 74 (26%)
- Rounds settling within $25 of the target: 714, wrong winner 79 (11%)
- Rounds settling within $50 of the target: 1230, wrong winner 79 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 374 (goal: 300)
- Simulated paper trades: 112 · no-trade (expired/unconfirmed): 262
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 47/112 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -145.32 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 381
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 189/374 | 185 | 0 | +115.08 |
| 10s | 179/374 | 195 | 0 | +90.41 |
| 20s | 155/374 | 219 | 0 | +16.28 |
| 30s | 112/374 | 262 | 0 | -145.32 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 232 · loops: 382736 · loops over 5s: 20 (0.01%)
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
