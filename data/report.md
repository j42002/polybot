# polybot report

Updated 2026-12-15 13:55 UTC | 26594 checkpoints logged | 25283 graded | 5407 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5359 settled rounds observed · 760 alerts (745 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5122 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 471
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1582 on 5359 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 361/745 · 10s 330/745 · 20s 282/745 · 30s 194/745
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 509 runs, stalls over 5s 50/839710 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26322 (book fallback used 9923) · bad close samples 107 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 456/744 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 167, of which right 116/167. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4805 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4765 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+314.15 | NO EDGE |
| Lean (bet the side BTC is on now) | 4768 | 67.9% | 67.8% | +0.000 | -0.012 to +0.013 | $+23.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2361 | 44.6% | 38.1% | +0.065 | +0.048 to +0.083 | $+1545.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 908 | 63.5% | 50.7% | +0.128 | +0.098 to +0.159 | $+1166.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2097 -> **model is sharper**

## 3:30 left (5069 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5017 | 66.3% | 64.5% | +0.018 | +0.007 to +0.030 | $+928.01 | PASSES |
| Lean (bet the side BTC is on now) | 5023 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+362.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2876 | 37.2% | 32.7% | +0.046 | +0.030 to +0.061 | $+1309.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 554 | 62.6% | 51.4% | +0.112 | +0.073 to +0.152 | $+622.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5122 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5045 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1414.58 | PASSES |
| Lean (bet the side BTC is on now) | 5052 | 75.9% | 75.3% | +0.006 | -0.006 to +0.017 | $+284.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3226 | 32.3% | 28.1% | +0.042 | +0.029 to +0.056 | $+1361.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 186 | 83.9% | 72.1% | +0.117 | +0.064 to +0.171 | $+218.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1686 -> **model is sharper**

## 2:00 left (5165 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4815 | 61.7% | 59.5% | +0.022 | +0.012 to +0.032 | $+1050.97 | PASSES |
| Lean (bet the side BTC is on now) | 4735 | 82.6% | 80.3% | +0.023 | +0.013 to +0.033 | $+1086.49 | PASSES |
| Edge (model beats the ask by 3c+) | 3856 | 21.0% | 19.4% | +0.016 | +0.006 to +0.026 | $+621.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 91.7% | 73.1% | +0.186 | +0.138 to +0.234 | $+247.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1270 -> **market is sharper**

## 1:00 left (5122 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3800 | 49.5% | 46.5% | +0.030 | +0.021 to +0.040 | $+1153.97 | PASSES |
| Lean (bet the side BTC is on now) | 3146 | 86.8% | 81.7% | +0.051 | +0.040 to +0.063 | $+1608.20 | PASSES |
| Edge (model beats the ask by 3c+) | 4511 | 14.7% | 11.7% | +0.029 | +0.022 to +0.037 | $+1326.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5373, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5372, bias $-2.83, sd $32.75 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6192 | 3154 | 55% | 57% |
| 60%-70% | 5694 | 3424 | 65% | 70% |
| 70%-80% | 4521 | 3047 | 75% | 83% |
| 80%-90% | 8865 | 4036 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5359 | 25103 | 0.1545 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5407 (5359 with decision logging, v16+)
- Markets with a signal: 1623
- Alerts attempted: 760 · delivered: 745 · delivery failed: 15
- Simulated fills (quote available, size not verified): 194
- Expired alerts: 551 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 658 markets, would have won 446, +579.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 284 markets, would have won 228, +778.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 694/745 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5593 · valid comparisons: 5122
- Missing/untrusted: 107 sampling gaps (>6s hole or <20 samples), 326 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.83, typical gap $7.52, worst $359.05
- Coinbase would have named the wrong winner: 120/5122 (2.3%)
- Rounds settling within $10 of the target: 576, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1415, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2514, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 744 (goal: 300)
- Simulated paper trades: 194 · no-trade (expired/unconfirmed): 550
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/194 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -147.35 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 760
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 361/744 | 383 | 0 | +513.76 |
| 10s | 330/744 | 414 | 0 | +459.62 |
| 20s | 282/744 | 462 | 0 | +202.01 |
| 30s | 194/744 | 550 | 0 | -147.35 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 509 · loops: 839710 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
