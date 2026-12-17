# polybot report

Updated 2026-12-17 20:01 UTC | 29306 checkpoints logged | 27786 graded | 5963 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5915 settled rounds observed · 818 alerts (802 delivered) · **211 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5647 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 572
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1586 on 5915 rounds -> model sharper
3. **Simulated profit after fees:** -155.99 on 211 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 211 trades at the live 0.11 coefficient -174.17 · zero fee -40.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 399/802 · 10s 360/802 · 20s 305/802 · 30s 211/802
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 566 runs, stalls over 5s 54/933750 loops, longest BTC price gap 21.8s · checks with no market quote 1406/29034 (book fallback used 10890) · bad close samples 120 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 211/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 211/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 493/801 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 211 tickets at every delay (right 92/211): 5s -225.36 · 10s -231.53 · 20s -225.12 · 30s -155.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 188, of which right 131/188. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5274 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5234 | 66.0% | 65.7% | +0.002 | -0.010 to +0.015 | $+126.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 5237 | 68.0% | 68.0% | +0.000 | -0.012 to +0.013 | $+24.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2580 | 44.2% | 37.8% | +0.064 | +0.046 to +0.081 | $+1640.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 980 | 63.7% | 50.6% | +0.131 | +0.101 to +0.160 | $+1281.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2094 -> **model is sharper**

## 3:30 left (5548 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5495 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+732.00 | PASSES |
| Lean (bet the side BTC is on now) | 5501 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+295.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3152 | 36.8% | 32.3% | +0.045 | +0.030 to +0.059 | $+1408.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 588 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+695.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5612 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5531 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1370.71 | PASSES |
| Lean (bet the side BTC is on now) | 5539 | 75.8% | 75.4% | +0.004 | -0.007 to +0.015 | $+220.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3517 | 31.7% | 27.8% | +0.040 | +0.027 to +0.053 | $+1390.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 201 | 84.1% | 72.1% | +0.119 | +0.068 to +0.171 | $+239.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1689 -> **model is sharper**

## 2:00 left (5703 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5321 | 61.9% | 59.7% | +0.023 | +0.013 to +0.032 | $+1207.59 | PASSES |
| Lean (bet the side BTC is on now) | 5235 | 82.4% | 80.3% | +0.021 | +0.011 to +0.031 | $+1106.51 | PASSES |
| Edge (model beats the ask by 3c+) | 4273 | 21.5% | 19.4% | +0.021 | +0.011 to +0.031 | $+903.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 152 | 92.1% | 72.7% | +0.194 | +0.150 to +0.238 | $+294.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1287 -> **model is sharper**

## 1:00 left (5649 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4205 | 49.3% | 46.5% | +0.028 | +0.019 to +0.037 | $+1179.06 | PASSES |
| Lean (bet the side BTC is on now) | 3493 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1701.08 | PASSES |
| Edge (model beats the ask by 3c+) | 4979 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1509.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0817 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5929, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5928, bias $-2.71, sd $32.13 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6768 | 3455 | 55% | 57% |
| 60%-70% | 6281 | 3777 | 65% | 70% |
| 70%-80% | 4967 | 3358 | 75% | 83% |
| 80%-90% | 9759 | 4447 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5915 | 27606 | 0.1547 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5963 (5915 with decision logging, v16+)
- Markets with a signal: 1755
- Alerts attempted: 818 · delivered: 802 · delivery failed: 16
- Simulated fills (quote available, size not verified): 211
- Expired alerts: 591 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 719 markets, would have won 492, +676.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 303 markets, would have won 244, +833.29 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 751/802 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6219 · valid comparisons: 5647
- Missing/untrusted: 120 sampling gaps (>6s hole or <20 samples), 414 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.22, worst $359.05
- Coinbase would have named the wrong winner: 125/5647 (2.2%)
- Rounds settling within $10 of the target: 641, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1562, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2766, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 801 (goal: 300)
- Simulated paper trades: 211 · no-trade (expired/unconfirmed): 590
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/211 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -155.99 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 818
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 399/801 | 402 | 0 | +591.63 |
| 10s | 360/801 | 441 | 0 | +488.85 |
| 20s | 305/801 | 496 | 0 | +206.13 |
| 30s | 211/801 | 590 | 0 | -155.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 566 · loops: 933750 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
