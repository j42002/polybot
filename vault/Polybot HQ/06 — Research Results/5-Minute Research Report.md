---
polybot_auto: true
updated: 2026-12-12 06:08 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-12 05:16 UTC | 22203 checkpoints logged | 21060 graded | 4512 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4464 settled rounds observed · 660 alerts (650 delivered) · **167 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 99/4267 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 391
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1582 on 4464 rounds -> model sharper
3. **Simulated profit after fees:** -142.32 on 167 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.64 to +0.93
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 167 trades at the live 0.11 coefficient -156.68 · zero fee -51.54. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 290/650 · 10s 269/650 · 20s 230/650 · 30s 167/650
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 424 runs, stalls over 5s 40/699490 loops, longest BTC price gap 21.8s · checks with no market quote 1029/21931 (book fallback used 8154) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 167/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 167/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 397/649 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 167 tickets at every delay (right 72/167): 5s -185.23 · 10s -190.89 · 20s -181.56 · 30s -142.32. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3974 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3934 | 65.8% | 65.5% | +0.003 | -0.012 to +0.017 | $+111.42 | NO EDGE |
| Lean (bet the side BTC is on now) | 3937 | 67.9% | 67.7% | +0.001 | -0.013 to +0.016 | $+49.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1999 | 45.1% | 38.0% | +0.070 | +0.051 to +0.090 | $+1407.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 783 | 63.5% | 50.6% | +0.129 | +0.096 to +0.162 | $+1009.66 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2116 -> **model is sharper**

## 3:30 left (4223 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4171 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+837.26 | PASSES |
| Lean (bet the side BTC is on now) | 4177 | 72.7% | 71.8% | +0.009 | -0.004 to +0.022 | $+372.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2422 | 37.9% | 32.8% | +0.051 | +0.034 to +0.068 | $+1236.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 473 | 63.0% | 51.4% | +0.116 | +0.074 to +0.158 | $+548.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1881 -> **model is sharper**

## 3:00 left (4273 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4200 | 66.8% | 63.5% | +0.033 | +0.021 to +0.046 | $+1398.11 | PASSES |
| Lean (bet the side BTC is on now) | 4204 | 75.9% | 75.3% | +0.006 | -0.006 to +0.019 | $+261.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2703 | 32.2% | 28.1% | +0.042 | +0.027 to +0.056 | $+1122.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1681 -> **model is sharper**

## 2:00 left (4316 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3995 | 61.8% | 59.4% | +0.024 | +0.013 to +0.035 | $+954.69 | PASSES |
| Lean (bet the side BTC is on now) | 3924 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+946.07 | PASSES |
| Edge (model beats the ask by 3c+) | 3236 | 21.0% | 19.2% | +0.017 | +0.006 to +0.028 | $+553.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 107 | 90.7% | 73.1% | +0.176 | +0.120 to +0.232 | $+188.13 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1266 vs market 0.1264 -> **market is sharper**

## 1:00 left (4274 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3152 | 49.4% | 46.0% | +0.034 | +0.023 to +0.044 | $+1061.77 | PASSES |
| Lean (bet the side BTC is on now) | 2584 | 87.1% | 81.4% | +0.057 | +0.044 to +0.069 | $+1465.54 | PASSES |
| Edge (model beats the ask by 3c+) | 3771 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1079.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0796 vs market 0.0875 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4478, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4477, bias $-3.65, sd $34.99 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5145 | 2623 | 55% | 58% |
| 60%-70% | 4670 | 2825 | 65% | 71% |
| 70%-80% | 3774 | 2536 | 75% | 82% |
| 80%-90% | 7460 | 3377 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4464 | 20880 | 0.1539 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4512 (4464 with decision logging, v16+)
- Markets with a signal: 1386
- Alerts attempted: 660 · delivered: 650 · delivery failed: 10
- Simulated fills (quote available, size not verified): 167
- Expired alerts: 483 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 547 markets, would have won 374, +508.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 603/650 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4658 · valid comparisons: 4267
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 263 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.65, typical gap $7.87, worst $359.05
- Coinbase would have named the wrong winner: 99/4267 (2.3%)
- Rounds settling within $10 of the target: 441, wrong winner 93 (21%)
- Rounds settling within $25 of the target: 1097, wrong winner 99 (9%)
- Rounds settling within $50 of the target: 1970, wrong winner 99 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 649 (goal: 300)
- Simulated paper trades: 167 · no-trade (expired/unconfirmed): 482
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 72/167 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -142.32 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 660
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 290/649 | 359 | 0 | +317.48 |
| 10s | 269/649 | 380 | 0 | +268.39 |
| 20s | 230/649 | 419 | 0 | +85.28 |
| 30s | 167/649 | 482 | 0 | -142.32 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 424 · loops: 699490 · loops over 5s: 40 (0.01%)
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
