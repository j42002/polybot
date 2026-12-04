---
polybot_auto: true
updated: 2026-12-04 10:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 10:27 UTC | 12130 checkpoints logged | 11689 graded | 2474 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2426 settled rounds observed · 369 alerts (363 delivered) · **109 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2347 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 146
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1587 on 2426 rounds -> model sharper
3. **Simulated profit after fees:** -138.60 on 109 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.44 to +0.89
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 109 trades at the live 0.11 coefficient -147.91 · zero fee -79.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 184/363 · 10s 174/363 · 20s 152/363 · 30s 109/363
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 227 runs, stalls over 5s 20/374486 loops, longest BTC price gap 21.8s · checks with no market quote 344/11858 (book fallback used 4815) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 109/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 109/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 217/363 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 109 tickets at every delay (right 46/109): 5s -159.63 · 10s -161.72 · 20s -151.43 · 30s -138.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 75, of which right 50/75. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2228 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2216 | 66.5% | 65.7% | +0.008 | -0.011 to +0.027 | $+172.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 2219 | 67.6% | 68.0% | -0.004 | -0.023 to +0.015 | $-91.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1162 | 45.3% | 39.2% | +0.060 | +0.035 to +0.086 | $+702.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 485 | 62.5% | 51.2% | +0.113 | +0.070 to +0.156 | $+548.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2100 -> **model is sharper**

## 3:30 left (2361 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2340 | 65.7% | 64.4% | +0.013 | -0.004 to +0.031 | $+306.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2346 | 72.6% | 72.0% | +0.006 | -0.011 to +0.024 | $+148.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1380 | 37.4% | 33.3% | +0.041 | +0.018 to +0.063 | $+563.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 258 | 59.3% | 50.9% | +0.084 | +0.025 to +0.143 | $+216.88 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1882 -> **model is sharper**

## 3:00 left (2379 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2347 | 67.3% | 64.1% | +0.032 | +0.016 to +0.049 | $+760.05 | PASSES |
| Lean (bet the side BTC is on now) | 2350 | 76.0% | 75.5% | +0.005 | -0.012 to +0.021 | $+105.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1525 | 31.7% | 28.7% | +0.029 | +0.010 to +0.049 | $+447.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1658 -> **model is sharper**

## 2:00 left (2379 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2201 | 61.0% | 59.4% | +0.015 | +0.000 to +0.031 | $+338.93 | PASSES |
| Lean (bet the side BTC is on now) | 2157 | 81.5% | 80.5% | +0.011 | -0.005 to +0.026 | $+227.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1800 | 20.8% | 19.4% | +0.014 | -0.002 to +0.029 | $+245.34 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 87.5% | 72.6% | +0.149 | +0.066 to +0.232 | $+95.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1289 -> **market is sharper**

## 1:00 left (2342 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1711 | 48.9% | 46.0% | +0.029 | +0.014 to +0.043 | $+492.94 | PASSES |
| Lean (bet the side BTC is on now) | 1405 | 85.6% | 81.4% | +0.042 | +0.024 to +0.060 | $+593.08 | PASSES |
| Edge (model beats the ask by 3c+) | 2087 | 14.1% | 11.5% | +0.027 | +0.016 to +0.038 | $+555.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0856 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2469, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2468, bias $-4.72, sd $30.60 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2758 | 1407 | 55% | 57% |
| 60%-70% | 2560 | 1540 | 65% | 70% |
| 70%-80% | 2111 | 1405 | 75% | 81% |
| 80%-90% | 4249 | 1857 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2426 | 11509 | 0.1561 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2474 (2426 with decision logging, v16+)
- Markets with a signal: 824
- Alerts attempted: 369 · delivered: 363 · delivery failed: 6
- Simulated fills (quote available, size not verified): 109
- Expired alerts: 254 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 329 markets, would have won 216, +198.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 169 markets, would have won 131, +422.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 329/363 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2493 · valid comparisons: 2347
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 90 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.60, typical gap $5.82, worst $109.38
- Coinbase would have named the wrong winner: 78/2347 (3.3%)
- Rounds settling within $10 of the target: 288, wrong winner 73 (25%)
- Rounds settling within $25 of the target: 710, wrong winner 78 (11%)
- Rounds settling within $50 of the target: 1218, wrong winner 78 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 363 (goal: 300)
- Simulated paper trades: 109 · no-trade (expired/unconfirmed): 254
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 46/109 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -138.60 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 369
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 184/363 | 179 | 0 | +96.87 |
| 10s | 174/363 | 189 | 0 | +72.20 |
| 20s | 152/363 | 211 | 0 | +19.35 |
| 30s | 109/363 | 254 | 0 | -138.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 227 · loops: 374486 · loops over 5s: 20 (0.01%)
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
