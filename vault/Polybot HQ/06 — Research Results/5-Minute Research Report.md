---
polybot_auto: true
updated: 2026-12-12 15:33 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-12 14:45 UTC | 22677 checkpoints logged | 21497 graded | 4608 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4560 settled rounds observed · 676 alerts (666 delivered) · **174 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 104/4361 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 407
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1581 on 4560 rounds -> model sharper
3. **Simulated profit after fees:** -156.12 on 174 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.64 to +0.84
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 174 trades at the live 0.11 coefficient -171.06 · zero fee -61.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 302/666 · 10s 280/666 · 20s 238/666 · 30s 174/666
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 434 runs, stalls over 5s 40/715990 loops, longest BTC price gap 21.8s · checks with no market quote 1067/22405 (book fallback used 8327) · bad close samples 91 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 174/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 174/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 407/664 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 174 tickets at every delay (right 75/174): 5s -195.28 · 10s -201.41 · 20s -193.01 · 30s -156.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 128, of which right 90/128. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4058 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4018 | 65.8% | 65.6% | +0.003 | -0.012 to +0.017 | $+107.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 4021 | 67.8% | 67.8% | +0.000 | -0.014 to +0.014 | $+4.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2043 | 44.9% | 38.0% | +0.070 | +0.050 to +0.089 | $+1422.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 800 | 63.2% | 50.5% | +0.127 | +0.095 to +0.160 | $+1019.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2114 -> **model is sharper**

## 3:30 left (4310 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4258 | 66.4% | 64.4% | +0.020 | +0.007 to +0.033 | $+852.08 | PASSES |
| Lean (bet the side BTC is on now) | 4264 | 72.6% | 71.8% | +0.008 | -0.005 to +0.021 | $+328.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2465 | 37.8% | 32.8% | +0.050 | +0.034 to +0.067 | $+1239.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 481 | 62.8% | 51.5% | +0.113 | +0.071 to +0.155 | $+543.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1880 -> **model is sharper**

## 3:00 left (4360 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4285 | 66.6% | 63.4% | +0.032 | +0.019 to +0.044 | $+1353.05 | PASSES |
| Lean (bet the side BTC is on now) | 4291 | 75.8% | 75.3% | +0.005 | -0.007 to +0.018 | $+229.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2753 | 32.1% | 28.1% | +0.041 | +0.026 to +0.055 | $+1122.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 163 | 85.9% | 72.1% | +0.138 | +0.083 to +0.192 | $+224.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1679 -> **model is sharper**

## 2:00 left (4405 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4083 | 61.9% | 59.5% | +0.023 | +0.012 to +0.034 | $+954.84 | PASSES |
| Lean (bet the side BTC is on now) | 4010 | 82.7% | 80.3% | +0.024 | +0.013 to +0.036 | $+978.88 | PASSES |
| Edge (model beats the ask by 3c+) | 3293 | 20.9% | 19.2% | +0.017 | +0.006 to +0.029 | $+574.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 110 | 90.9% | 73.2% | +0.177 | +0.123 to +0.231 | $+194.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1265 vs market 0.1264 -> **market is sharper**

## 1:00 left (4364 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3218 | 49.3% | 46.0% | +0.032 | +0.022 to +0.043 | $+1042.94 | PASSES |
| Lean (bet the side BTC is on now) | 2641 | 87.1% | 81.5% | +0.056 | +0.043 to +0.069 | $+1481.46 | PASSES |
| Edge (model beats the ask by 3c+) | 3849 | 14.5% | 11.7% | +0.029 | +0.021 to +0.037 | $+1098.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0801 vs market 0.0877 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4574, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4573, bias $-3.52, sd $34.66 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5246 | 2677 | 55% | 57% |
| 60%-70% | 4770 | 2886 | 65% | 70% |
| 70%-80% | 3857 | 2591 | 75% | 83% |
| 80%-90% | 7613 | 3448 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4560 | 21317 | 0.154 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4608 (4560 with decision logging, v16+)
- Markets with a signal: 1414
- Alerts attempted: 676 · delivered: 666 · delivery failed: 10
- Simulated fills (quote available, size not verified): 174
- Expired alerts: 492 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 558 markets, would have won 378, +484.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 252 markets, would have won 202, +700.26 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 618/666 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4768 · valid comparisons: 4361
- Missing/untrusted: 91 sampling gaps (>6s hole or <20 samples), 278 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.54, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 104/4361 (2.4%)
- Rounds settling within $10 of the target: 459, wrong winner 98 (21%)
- Rounds settling within $25 of the target: 1140, wrong winner 104 (9%)
- Rounds settling within $50 of the target: 2034, wrong winner 104 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 664 (goal: 300)
- Simulated paper trades: 174 · no-trade (expired/unconfirmed): 490
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 75/174 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -156.12 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 676
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 302/664 | 362 | 0 | +348.59 |
| 10s | 280/664 | 384 | 0 | +309.45 |
| 20s | 238/664 | 426 | 0 | +87.66 |
| 30s | 174/664 | 490 | 0 | -156.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 434 · loops: 715990 · loops over 5s: 40 (0.01%)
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
