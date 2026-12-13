# polybot report

Updated 2026-12-13 10:41 UTC | 23772 checkpoints logged | 22533 graded | 4829 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4781 settled rounds observed · 707 alerts (695 delivered) · **184 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 111/4573 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 426
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1584 on 4781 rounds -> model sharper
3. **Simulated profit after fees:** -85.57 on 184 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.17 to +1.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 184 trades at the live 0.11 coefficient -101.30 · zero fee +13.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 324/695 · 10s 300/695 · 20s 256/695 · 30s 184/695
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 455 runs, stalls over 5s 43/750630 loops, longest BTC price gap 21.8s · checks with no market quote 1125/23500 (book fallback used 8754) · bad close samples 95 · undelivered alerts 12 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 184/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 184/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 427/694 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 184 tickets at every delay (right 83/184): 5s -142.14 · 10s -148.27 · 20s -141.72 · 30s -85.57. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 140, of which right 95/140. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4259 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4219 | 65.7% | 65.5% | +0.002 | -0.011 to +0.016 | $+104.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 4222 | 67.7% | 67.6% | +0.001 | -0.013 to +0.014 | $+24.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2123 | 45.2% | 38.2% | +0.070 | +0.051 to +0.089 | $+1482.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 836 | 63.4% | 50.5% | +0.129 | +0.096 to +0.161 | $+1074.63 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2113 -> **model is sharper**

## 3:30 left (4516 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4464 | 66.3% | 64.4% | +0.019 | +0.007 to +0.032 | $+861.24 | PASSES |
| Lean (bet the side BTC is on now) | 4470 | 72.5% | 71.7% | +0.008 | -0.005 to +0.020 | $+346.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2574 | 38.3% | 33.1% | +0.052 | +0.036 to +0.068 | $+1334.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 503 | 63.2% | 51.6% | +0.116 | +0.075 to +0.157 | $+583.17 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1882 -> **model is sharper**

## 3:00 left (4567 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4492 | 66.4% | 63.5% | +0.029 | +0.017 to +0.041 | $+1300.87 | PASSES |
| Lean (bet the side BTC is on now) | 4498 | 75.6% | 75.2% | +0.005 | -0.007 to +0.017 | $+215.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2878 | 32.6% | 28.3% | +0.043 | +0.028 to +0.057 | $+1231.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 173 | 85.0% | 72.0% | +0.130 | +0.076 to +0.184 | $+224.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1687 -> **model is sharper**

## 2:00 left (4616 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4286 | 61.8% | 59.5% | +0.023 | +0.012 to +0.033 | $+970.07 | PASSES |
| Lean (bet the side BTC is on now) | 4211 | 82.6% | 80.1% | +0.025 | +0.014 to +0.036 | $+1043.65 | PASSES |
| Edge (model beats the ask by 3c+) | 3449 | 21.2% | 19.5% | +0.017 | +0.006 to +0.027 | $+570.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 91.7% | 73.1% | +0.186 | +0.136 to +0.236 | $+225.08 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1268 -> **market is sharper**

## 1:00 left (4575 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3396 | 49.4% | 46.4% | +0.030 | +0.020 to +0.040 | $+1026.64 | PASSES |
| Lean (bet the side BTC is on now) | 2801 | 87.0% | 81.5% | +0.055 | +0.042 to +0.067 | $+1531.09 | PASSES |
| Edge (model beats the ask by 3c+) | 4024 | 14.7% | 11.8% | +0.029 | +0.021 to +0.037 | $+1158.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0880 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4795, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4794, bias $-3.22, sd $34.01 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5538 | 2825 | 55% | 57% |
| 60%-70% | 5037 | 3044 | 65% | 71% |
| 70%-80% | 4025 | 2715 | 75% | 83% |
| 80%-90% | 7922 | 3603 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4781 | 22353 | 0.1543 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4829 (4781 with decision logging, v16+)
- Markets with a signal: 1482
- Alerts attempted: 707 · delivered: 695 · delivery failed: 12
- Simulated fills (quote available, size not verified): 184
- Expired alerts: 511 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 589 markets, would have won 402, +533.63 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 262 markets, would have won 210, +721.32 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 646/695 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4999 · valid comparisons: 4573
- Missing/untrusted: 95 sampling gaps (>6s hole or <20 samples), 293 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.21, typical gap $7.81, worst $359.05
- Coinbase would have named the wrong winner: 111/4573 (2.4%)
- Rounds settling within $10 of the target: 508, wrong winner 105 (21%)
- Rounds settling within $25 of the target: 1251, wrong winner 111 (9%)
- Rounds settling within $50 of the target: 2210, wrong winner 111 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 694 (goal: 300)
- Simulated paper trades: 184 · no-trade (expired/unconfirmed): 510
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/184 = 45% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -85.57 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 707
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 324/694 | 370 | 0 | +408.12 |
| 10s | 300/694 | 394 | 0 | +389.85 |
| 20s | 256/694 | 438 | 0 | +160.33 |
| 30s | 184/694 | 510 | 0 | -85.57 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 455 · loops: 750630 · loops over 5s: 43 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
