---
polybot_auto: true
updated: 2026-12-04 01:58 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 01:55 UTC | 11663 checkpoints logged | 11265 graded | 2378 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2330 settled rounds observed · 356 alerts (350 delivered) · **107 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2256 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 138
2. **Model vs market accuracy (Brier, lower is better):** model 0.1568 vs market 0.1593 on 2330 rounds -> model sharper
3. **Simulated profit after fees:** -151.63 on 107 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.61 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 107 trades at the live 0.11 coefficient -160.82 · zero fee -93.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 178/350 · 10s 168/350 · 20s 148/350 · 30s 107/350
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 218 runs, stalls over 5s 20/359636 loops, longest BTC price gap 21.8s · checks with no market quote 301/11391 (book fallback used 4675) · bad close samples 47 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 107/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 107/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 207/350 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 107 tickets at every delay (right 44/107): 5s -176.95 · 10s -179.04 · 20s -164.46 · 30s -151.63. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 71, of which right 46/71. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2162 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2150 | 66.4% | 65.7% | +0.007 | -0.012 to +0.027 | $+158.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 2153 | 67.3% | 67.9% | -0.006 | -0.025 to +0.014 | $-125.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1131 | 45.4% | 39.4% | +0.061 | +0.035 to +0.087 | $+688.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 477 | 62.3% | 51.2% | +0.111 | +0.068 to +0.154 | $+528.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2106 -> **model is sharper**

## 3:30 left (2277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2256 | 66.0% | 64.6% | +0.014 | -0.004 to +0.031 | $+307.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 2262 | 72.4% | 72.0% | +0.004 | -0.014 to +0.022 | $+92.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1330 | 37.2% | 33.3% | +0.039 | +0.016 to +0.062 | $+517.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 247 | 58.3% | 50.9% | +0.074 | +0.013 to +0.134 | $+182.60 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1877 -> **model is sharper**

## 3:00 left (2288 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2256 | 67.3% | 64.1% | +0.032 | +0.016 to +0.049 | $+730.77 | PASSES |
| Lean (bet the side BTC is on now) | 2259 | 75.7% | 75.5% | +0.002 | -0.015 to +0.019 | $+42.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1471 | 31.9% | 28.8% | +0.031 | +0.011 to +0.051 | $+449.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 106 | 85.8% | 72.1% | +0.137 | +0.069 to +0.205 | $+145.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1663 -> **model is sharper**

## 2:00 left (2287 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2114 | 60.8% | 59.4% | +0.014 | -0.001 to +0.030 | $+296.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 2071 | 81.2% | 80.5% | +0.007 | -0.009 to +0.022 | $+135.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1731 | 20.9% | 19.4% | +0.015 | -0.000 to +0.031 | $+264.05 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 61 | 86.9% | 72.3% | +0.146 | +0.059 to +0.233 | $+88.94 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1299 -> **market is sharper**

## 1:00 left (2251 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1645 | 48.7% | 45.8% | +0.029 | +0.014 to +0.044 | $+472.96 | PASSES |
| Lean (bet the side BTC is on now) | 1349 | 85.2% | 81.4% | +0.039 | +0.020 to +0.057 | $+521.35 | PASSES |
| Edge (model beats the ask by 3c+) | 2007 | 14.1% | 11.4% | +0.027 | +0.015 to +0.038 | $+533.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0869 vs market 0.0910 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2373, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2372, bias $-4.73, sd $30.01 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2664 | 1352 | 55% | 56% |
| 60%-70% | 2454 | 1480 | 65% | 69% |
| 70%-80% | 2043 | 1354 | 75% | 80% |
| 80%-90% | 4093 | 1781 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2330 | 11085 | 0.1568 | 0.1593 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2378 (2330 with decision logging, v16+)
- Markets with a signal: 800
- Alerts attempted: 356 · delivered: 350 · delivery failed: 6
- Simulated fills (quote available, size not verified): 107
- Expired alerts: 243 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 320 markets, would have won 208, +175.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 167 markets, would have won 129, +410.96 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 317/350 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2394 · valid comparisons: 2256
- Missing/untrusted: 47 sampling gaps (>6s hole or <20 samples), 83 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.66, typical gap $5.83, worst $109.38
- Coinbase would have named the wrong winner: 77/2256 (3.4%)
- Rounds settling within $10 of the target: 282, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 699, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1201, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 350 (goal: 300)
- Simulated paper trades: 107 · no-trade (expired/unconfirmed): 243
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/107 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -151.63 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 356
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 178/350 | 172 | 0 | +40.18 |
| 10s | 168/350 | 182 | 0 | +15.51 |
| 20s | 148/350 | 202 | 0 | -21.61 |
| 30s | 107/350 | 243 | 0 | -151.63 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 218 · loops: 359636 · loops over 5s: 20 (0.01%)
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
