---
polybot_auto: true
updated: 2026-12-12 08:00 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-12 07:10 UTC | 22309 checkpoints logged | 21154 graded | 4534 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4486 settled rounds observed · 664 alerts (654 delivered) · **168 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 103/4289 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 391
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1581 on 4486 rounds -> model sharper
3. **Simulated profit after fees:** -152.86 on 168 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.69 to +0.87
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 168 trades at the live 0.11 coefficient -167.31 · zero fee -61.54. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 292/654 · 10s 271/654 · 20s 231/654 · 30s 168/654
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 426 runs, stalls over 5s 40/702790 loops, longest BTC price gap 21.8s · checks with no market quote 1042/22037 (book fallback used 8191) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 168/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 168/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 400/653 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 168 tickets at every delay (right 72/168): 5s -195.77 · 10s -201.43 · 20s -192.10 · 30s -152.86. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 124, of which right 87/124. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3992 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3952 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+122.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 3955 | 67.9% | 67.7% | +0.001 | -0.013 to +0.016 | $+47.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2006 | 45.1% | 38.0% | +0.071 | +0.051 to +0.090 | $+1418.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 787 | 63.5% | 50.6% | +0.130 | +0.097 to +0.163 | $+1020.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2115 -> **model is sharper**

## 3:30 left (4241 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4189 | 66.4% | 64.3% | +0.020 | +0.007 to +0.033 | $+843.85 | PASSES |
| Lean (bet the side BTC is on now) | 4195 | 72.7% | 71.8% | +0.009 | -0.004 to +0.022 | $+381.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2428 | 37.8% | 32.8% | +0.050 | +0.034 to +0.067 | $+1225.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 474 | 62.9% | 51.4% | +0.114 | +0.072 to +0.157 | $+542.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1880 -> **model is sharper**

## 3:00 left (4291 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4218 | 66.7% | 63.4% | +0.033 | +0.021 to +0.045 | $+1389.20 | PASSES |
| Lean (bet the side BTC is on now) | 4222 | 75.9% | 75.3% | +0.006 | -0.006 to +0.019 | $+273.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2713 | 32.2% | 28.1% | +0.041 | +0.026 to +0.056 | $+1113.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1679 -> **model is sharper**

## 2:00 left (4335 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4014 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+939.36 | PASSES |
| Lean (bet the side BTC is on now) | 3943 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+942.96 | PASSES |
| Edge (model beats the ask by 3c+) | 3248 | 20.9% | 19.2% | +0.017 | +0.006 to +0.028 | $+554.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1263 -> **market is sharper**

## 1:00 left (4295 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3168 | 49.3% | 46.0% | +0.033 | +0.022 to +0.044 | $+1045.55 | PASSES |
| Lean (bet the side BTC is on now) | 2598 | 87.1% | 81.5% | +0.056 | +0.044 to +0.069 | $+1466.31 | PASSES |
| Edge (model beats the ask by 3c+) | 3790 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1086.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0799 vs market 0.0877 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4500, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4499, bias $-3.61, sd $34.91 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5169 | 2637 | 55% | 57% |
| 60%-70% | 4691 | 2837 | 65% | 71% |
| 70%-80% | 3789 | 2547 | 75% | 83% |
| 80%-90% | 7494 | 3394 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4486 | 20974 | 0.1539 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4534 (4486 with decision logging, v16+)
- Markets with a signal: 1391
- Alerts attempted: 664 · delivered: 654 · delivery failed: 10
- Simulated fills (quote available, size not verified): 168
- Expired alerts: 486 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 548 markets, would have won 374, +501.75 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 607/654 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4680 · valid comparisons: 4289
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 263 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.63, typical gap $7.86, worst $359.05
- Coinbase would have named the wrong winner: 103/4289 (2.4%)
- Rounds settling within $10 of the target: 447, wrong winner 97 (22%)
- Rounds settling within $25 of the target: 1109, wrong winner 103 (9%)
- Rounds settling within $50 of the target: 1988, wrong winner 103 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 653 (goal: 300)
- Simulated paper trades: 168 · no-trade (expired/unconfirmed): 485
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 72/168 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -152.86 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 664
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 292/653 | 361 | 0 | +324.11 |
| 10s | 271/653 | 382 | 0 | +275.02 |
| 20s | 231/653 | 422 | 0 | +74.74 |
| 30s | 168/653 | 485 | 0 | -152.86 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 426 · loops: 702790 · loops over 5s: 40 (0.01%)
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
