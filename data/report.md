# polybot report

Updated 2026-12-16 19:20 UTC | 28114 checkpoints logged | 26800 graded | 5720 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5672 settled rounds observed · 790 alerts (774 delivered) · **203 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 123/5417 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 517
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1584 on 5672 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 203 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.21 to +1.08
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 203 trades at the live 0.11 coefficient -132.14 · zero fee -4.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 382/774 · 10s 349/774 · 20s 296/774 · 30s 203/774
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 540 runs, stalls over 5s 53/890851 loops, longest BTC price gap 21.8s · checks with no market quote 1200/27842 (book fallback used 10614) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 203/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 203/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 475/772 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 203 tickets at every delay (right 90/203): 5s -182.67 · 10s -188.84 · 20s -182.43 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 178, of which right 124/178. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5110 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5070 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+158.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 5073 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-9.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2511 | 44.4% | 37.8% | +0.066 | +0.048 to +0.083 | $+1650.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 953 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1278.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (5377 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5324 | 66.0% | 64.6% | +0.015 | +0.003 to +0.026 | $+779.15 | PASSES |
| Lean (bet the side BTC is on now) | 5330 | 72.6% | 72.0% | +0.006 | -0.005 to +0.018 | $+327.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3048 | 36.8% | 32.3% | +0.044 | +0.029 to +0.059 | $+1351.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 574 | 62.9% | 51.2% | +0.117 | +0.079 to +0.155 | $+671.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1879 -> **model is sharper**

## 3:00 left (5430 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5350 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1423.26 | PASSES |
| Lean (bet the side BTC is on now) | 5357 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+289.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3415 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1371.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 195 | 84.1% | 72.1% | +0.120 | +0.068 to +0.172 | $+234.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1686 -> **model is sharper**

## 2:00 left (5466 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5096 | 61.8% | 59.7% | +0.021 | +0.011 to +0.031 | $+1063.20 | PASSES |
| Lean (bet the side BTC is on now) | 5013 | 82.6% | 80.3% | +0.023 | +0.013 to +0.033 | $+1140.69 | PASSES |
| Edge (model beats the ask by 3c+) | 4086 | 21.1% | 19.3% | +0.018 | +0.008 to +0.028 | $+747.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 143 | 92.3% | 73.1% | +0.192 | +0.148 to +0.237 | $+274.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1275 -> **market is sharper**

## 1:00 left (5417 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4025 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1116.96 | PASSES |
| Lean (bet the side BTC is on now) | 3335 | 86.8% | 81.9% | +0.049 | +0.037 to +0.060 | $+1619.57 | PASSES |
| Edge (model beats the ask by 3c+) | 4775 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1434.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5686, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5685, bias $-2.81, sd $32.46 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6554 | 3342 | 55% | 57% |
| 60%-70% | 6053 | 3636 | 65% | 70% |
| 70%-80% | 4801 | 3243 | 75% | 83% |
| 80%-90% | 9381 | 4271 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5672 | 26620 | 0.1547 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5720 (5672 with decision logging, v16+)
- Markets with a signal: 1702
- Alerts attempted: 790 · delivered: 774 · delivery failed: 16
- Simulated fills (quote available, size not verified): 203
- Expired alerts: 571 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 702 markets, would have won 481, +679.81 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 294 markets, would have won 237, +814.14 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 723/774 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5934 · valid comparisons: 5417
- Missing/untrusted: 114 sampling gaps (>6s hole or <20 samples), 365 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.78, typical gap $7.35, worst $359.05
- Coinbase would have named the wrong winner: 123/5417 (2.3%)
- Rounds settling within $10 of the target: 606, wrong winner 117 (19%)
- Rounds settling within $25 of the target: 1484, wrong winner 123 (8%)
- Rounds settling within $50 of the target: 2633, wrong winner 123 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 772 (goal: 300)
- Simulated paper trades: 203 · no-trade (expired/unconfirmed): 569
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 90/203 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 790
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 381/772 | 391 | 0 | +591.19 |
| 10s | 348/772 | 424 | 0 | +534.84 |
| 20s | 296/772 | 476 | 0 | +259.28 |
| 30s | 203/772 | 569 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 540 · loops: 890851 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
