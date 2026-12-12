# polybot report

Updated 2026-12-12 17:36 UTC | 22834 checkpoints logged | 21646 graded | 4640 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4592 settled rounds observed · 678 alerts (668 delivered) · **174 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 104/4391 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 410
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1585 on 4592 rounds -> model sharper
3. **Simulated profit after fees:** -156.12 on 174 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.64 to +0.84
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 174 trades at the live 0.11 coefficient -171.06 · zero fee -61.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 304/668 · 10s 281/668 · 20s 239/668 · 30s 174/668
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 437 runs, stalls over 5s 40/720940 loops, longest BTC price gap 21.8s · checks with no market quote 1074/22562 (book fallback used 8387) · bad close samples 92 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 174/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 174/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 408/667 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 174 tickets at every delay (right 75/174): 5s -195.28 · 10s -201.41 · 20s -193.01 · 30s -156.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 130, of which right 90/130. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4086 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4046 | 65.8% | 65.5% | +0.002 | -0.012 to +0.016 | $+92.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 4049 | 67.7% | 67.7% | -0.000 | -0.014 to +0.014 | $-12.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2053 | 45.0% | 38.0% | +0.070 | +0.051 to +0.089 | $+1435.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 804 | 63.3% | 50.5% | +0.128 | +0.095 to +0.161 | $+1029.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2115 -> **model is sharper**

## 3:30 left (4340 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4288 | 66.3% | 64.4% | +0.019 | +0.006 to +0.032 | $+828.48 | PASSES |
| Lean (bet the side BTC is on now) | 4294 | 72.5% | 71.8% | +0.007 | -0.006 to +0.020 | $+289.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2479 | 37.9% | 32.8% | +0.051 | +0.034 to +0.068 | $+1264.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 485 | 62.7% | 51.5% | +0.112 | +0.070 to +0.154 | $+542.60 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1884 -> **model is sharper**

## 3:00 left (4390 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4315 | 66.6% | 63.5% | +0.031 | +0.019 to +0.043 | $+1337.48 | PASSES |
| Lean (bet the side BTC is on now) | 4321 | 75.7% | 75.3% | +0.004 | -0.008 to +0.017 | $+188.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2773 | 32.3% | 28.1% | +0.042 | +0.027 to +0.057 | $+1162.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 165 | 85.5% | 72.0% | +0.134 | +0.080 to +0.189 | $+221.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1685 -> **model is sharper**

## 2:00 left (4436 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4113 | 61.9% | 59.5% | +0.024 | +0.013 to +0.035 | $+970.92 | PASSES |
| Lean (bet the side BTC is on now) | 4040 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+965.82 | PASSES |
| Edge (model beats the ask by 3c+) | 3313 | 21.0% | 19.2% | +0.018 | +0.007 to +0.029 | $+603.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 110 | 90.9% | 73.2% | +0.177 | +0.123 to +0.231 | $+194.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1267 vs market 0.1268 -> **model is sharper**

## 1:00 left (4394 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3245 | 49.3% | 46.1% | +0.033 | +0.022 to +0.043 | $+1059.01 | PASSES |
| Lean (bet the side BTC is on now) | 2665 | 87.1% | 81.6% | +0.055 | +0.043 to +0.068 | $+1473.45 | PASSES |
| Edge (model beats the ask by 3c+) | 3874 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1127.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0803 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4606, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4605, bias $-3.47, sd $34.58 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5292 | 2700 | 55% | 57% |
| 60%-70% | 4815 | 2911 | 65% | 70% |
| 70%-80% | 3880 | 2611 | 75% | 83% |
| 80%-90% | 7648 | 3468 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4592 | 21466 | 0.1542 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4640 (4592 with decision logging, v16+)
- Markets with a signal: 1423
- Alerts attempted: 678 · delivered: 668 · delivery failed: 10
- Simulated fills (quote available, size not verified): 174
- Expired alerts: 494 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 564 markets, would have won 382, +492.45 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 253 markets, would have won 203, +704.33 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 620/668 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4801 · valid comparisons: 4391
- Missing/untrusted: 92 sampling gaps (>6s hole or <20 samples), 280 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.49, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 104/4391 (2.4%)
- Rounds settling within $10 of the target: 465, wrong winner 98 (21%)
- Rounds settling within $25 of the target: 1151, wrong winner 104 (9%)
- Rounds settling within $50 of the target: 2058, wrong winner 104 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 667 (goal: 300)
- Simulated paper trades: 174 · no-trade (expired/unconfirmed): 493
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 75/174 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -156.12 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 678
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 304/667 | 363 | 0 | +327.71 |
| 10s | 281/667 | 386 | 0 | +299.04 |
| 20s | 239/667 | 428 | 0 | +77.25 |
| 30s | 174/667 | 493 | 0 | -156.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 437 · loops: 720940 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
