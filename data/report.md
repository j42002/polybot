# polybot report

Updated 2026-12-15 04:25 UTC | 26072 checkpoints logged | 24760 graded | 5299 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5251 settled rounds observed · 749 alerts (734 delivered) · **193 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/5020 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 463
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5251 rounds -> model sharper
3. **Simulated profit after fees:** -136.83 on 193 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.37 to +0.95
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 193 trades at the live 0.11 coefficient -153.41 · zero fee -31.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 352/734 · 10s 323/734 · 20s 277/734 · 30s 193/734
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 499 runs, stalls over 5s 50/823210 loops, longest BTC price gap 21.8s · checks with no market quote 1198/25800 (book fallback used 9688) · bad close samples 105 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 193/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 193/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 448/733 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 193 tickets at every delay (right 85/193): 5s -192.98 · 10s -199.17 · 20s -192.76 · 30s -136.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 159, of which right 109/159. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4698 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4658 | 66.1% | 65.6% | +0.005 | -0.008 to +0.018 | $+243.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 4661 | 67.9% | 67.8% | +0.000 | -0.013 to +0.014 | $+20.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2313 | 44.7% | 38.1% | +0.066 | +0.048 to +0.084 | $+1527.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 888 | 63.4% | 50.7% | +0.127 | +0.096 to +0.159 | $+1131.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2100 -> **model is sharper**

## 3:30 left (4963 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4911 | 66.3% | 64.5% | +0.018 | +0.006 to +0.030 | $+899.88 | PASSES |
| Lean (bet the side BTC is on now) | 4917 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+324.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2821 | 37.4% | 32.7% | +0.046 | +0.031 to +0.062 | $+1304.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 546 | 62.6% | 51.5% | +0.111 | +0.072 to +0.151 | $+607.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1877 -> **model is sharper**

## 3:00 left (5017 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4940 | 66.3% | 63.5% | +0.028 | +0.017 to +0.040 | $+1391.33 | PASSES |
| Lean (bet the side BTC is on now) | 4947 | 75.7% | 75.3% | +0.005 | -0.007 to +0.016 | $+225.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3154 | 32.3% | 28.1% | +0.042 | +0.028 to +0.056 | $+1332.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1688 -> **model is sharper**

## 2:00 left (5062 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4715 | 61.7% | 59.5% | +0.022 | +0.012 to +0.032 | $+1049.58 | PASSES |
| Lean (bet the side BTC is on now) | 4635 | 82.5% | 80.2% | +0.023 | +0.013 to +0.033 | $+1063.47 | PASSES |
| Edge (model beats the ask by 3c+) | 3779 | 21.1% | 19.4% | +0.018 | +0.007 to +0.028 | $+668.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 129 | 92.2% | 73.1% | +0.192 | +0.145 to +0.239 | $+247.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1272 -> **market is sharper**

## 1:00 left (5020 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3726 | 49.6% | 46.5% | +0.031 | +0.021 to +0.041 | $+1155.43 | PASSES |
| Lean (bet the side BTC is on now) | 3078 | 86.9% | 81.7% | +0.052 | +0.040 to +0.064 | $+1599.97 | PASSES |
| Edge (model beats the ask by 3c+) | 4419 | 14.7% | 11.7% | +0.029 | +0.022 to +0.037 | $+1297.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5265, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5264, bias $-2.84, sd $32.89 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6056 | 3085 | 55% | 57% |
| 60%-70% | 5552 | 3345 | 65% | 70% |
| 70%-80% | 4434 | 2986 | 75% | 83% |
| 80%-90% | 8707 | 3958 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5251 | 24580 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5299 (5251 with decision logging, v16+)
- Markets with a signal: 1591
- Alerts attempted: 749 · delivered: 734 · delivery failed: 15
- Simulated fills (quote available, size not verified): 193
- Expired alerts: 541 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 642 markets, would have won 436, +563.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 280 markets, would have won 224, +762.49 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 683/734 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5483 · valid comparisons: 5020
- Missing/untrusted: 105 sampling gaps (>6s hole or <20 samples), 320 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.88, typical gap $7.57, worst $359.05
- Coinbase would have named the wrong winner: 119/5020 (2.4%)
- Rounds settling within $10 of the target: 565, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1390, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2461, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 733 (goal: 300)
- Simulated paper trades: 193 · no-trade (expired/unconfirmed): 540
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/193 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -136.83 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 749
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 352/733 | 381 | 0 | +453.14 |
| 10s | 323/733 | 410 | 0 | +414.86 |
| 20s | 277/733 | 456 | 0 | +183.79 |
| 30s | 193/733 | 540 | 0 | -136.83 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 499 · loops: 823210 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
