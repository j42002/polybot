---
polybot_auto: true
updated: 2026-12-05 16:46 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 16:46 UTC | 13701 checkpoints logged | 13199 graded | 2793 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2745 settled rounds observed · 425 alerts (418 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2652 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 192
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1586 on 2745 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/418 · 10s 190/418 · 20s 163/418 · 30s 119/418
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 259 runs, stalls over 5s 21/427281 loops, longest BTC price gap 21.8s · checks with no market quote 405/13429 (book fallback used 5382) · bad close samples 55 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 250/418 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2518 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2506 | 66.9% | 65.4% | +0.015 | -0.003 to +0.033 | $+378.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 2509 | 68.0% | 67.6% | +0.003 | -0.015 to +0.021 | $+77.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1302 | 45.8% | 39.1% | +0.067 | +0.043 to +0.092 | $+875.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 544 | 62.5% | 50.8% | +0.117 | +0.077 to +0.157 | $+637.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2109 -> **model is sharper**

## 3:30 left (2666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2645 | 65.6% | 64.2% | +0.014 | -0.002 to +0.031 | $+371.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 2651 | 72.5% | 71.6% | +0.009 | -0.008 to +0.025 | $+230.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1555 | 37.6% | 33.4% | +0.042 | +0.021 to +0.063 | $+648.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 301 | 60.5% | 51.0% | +0.095 | +0.041 to +0.149 | $+286.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1883 -> **model is sharper**

## 3:00 left (2687 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2654 | 67.4% | 63.9% | +0.035 | +0.020 to +0.051 | $+939.78 | PASSES |
| Lean (bet the side BTC is on now) | 2657 | 76.0% | 75.2% | +0.008 | -0.008 to +0.023 | $+207.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1722 | 32.1% | 28.8% | +0.032 | +0.014 to +0.051 | $+558.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 120 | 86.7% | 71.9% | +0.147 | +0.085 to +0.209 | $+176.65 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1666 -> **model is sharper**

## 2:00 left (2683 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2492 | 61.1% | 59.7% | +0.014 | +0.000 to +0.028 | $+357.17 | PASSES |
| Lean (bet the side BTC is on now) | 2445 | 81.8% | 80.3% | +0.015 | +0.000 to +0.029 | $+354.67 | PASSES |
| Edge (model beats the ask by 3c+) | 2031 | 20.8% | 19.6% | +0.012 | -0.002 to +0.026 | $+242.18 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 76 | 88.2% | 72.4% | +0.157 | +0.084 to +0.231 | $+119.66 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1276 -> **market is sharper**

## 1:00 left (2645 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1939 | 49.2% | 46.2% | +0.030 | +0.016 to +0.043 | $+573.07 | PASSES |
| Lean (bet the side BTC is on now) | 1598 | 86.0% | 81.5% | +0.045 | +0.028 to +0.061 | $+717.32 | PASSES |
| Edge (model beats the ask by 3c+) | 2351 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+653.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2788, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2787, bias $-4.93, sd $39.24 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3196 | 1624 | 55% | 57% |
| 60%-70% | 2907 | 1756 | 65% | 71% |
| 70%-80% | 2390 | 1591 | 75% | 81% |
| 80%-90% | 4695 | 2085 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2745 | 13019 | 0.1557 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2793 (2745 with decision logging, v16+)
- Markets with a signal: 939
- Alerts attempted: 425 · delivered: 418 · delivery failed: 7
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 299 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 373 markets, would have won 248, +258.58 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 190 markets, would have won 149, +497.14 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 380/418 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2844 · valid comparisons: 2652
- Missing/untrusted: 55 sampling gaps (>6s hole or <20 samples), 129 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.66, typical gap $9.00, worst $359.05
- Coinbase would have named the wrong winner: 82/2652 (3.1%)
- Rounds settling within $10 of the target: 298, wrong winner 76 (26%)
- Rounds settling within $25 of the target: 740, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1289, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 418 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 299
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 425
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/418 | 216 | 0 | +128.50 |
| 10s | 190/418 | 228 | 0 | +96.76 |
| 20s | 163/418 | 255 | 0 | -4.08 |
| 30s | 119/418 | 299 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 259 · loops: 427281 · loops over 5s: 21 (0.00%)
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
