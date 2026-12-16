# polybot report

Updated 2026-12-16 05:06 UTC | 27328 checkpoints logged | 26016 graded | 5558 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5510 settled rounds observed · 778 alerts (762 delivered) · **199 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5264 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 505
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1583 on 5510 rounds -> model sharper
3. **Simulated profit after fees:** -141.12 on 199 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.92
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 199 trades at the live 0.11 coefficient -158.18 · zero fee -33.14. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 374/762 · 10s 342/762 · 20s 291/762 · 30s 199/762
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 525 runs, stalls over 5s 53/866101 loops, longest BTC price gap 21.8s · checks with no market quote 1198/27056 (book fallback used 10249) · bad close samples 111 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 199/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 199/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 468/760 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 199 tickets at every delay (right 88/199): 5s -197.34 · 10s -203.53 · 20s -197.12 · 30s -141.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 175, of which right 122/175. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4953 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4913 | 66.0% | 65.6% | +0.004 | -0.009 to +0.017 | $+202.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 4916 | 67.9% | 67.9% | +0.000 | -0.013 to +0.013 | $+2.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2437 | 44.7% | 38.0% | +0.067 | +0.049 to +0.085 | $+1634.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 936 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1252.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (5218 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5165 | 66.4% | 64.6% | +0.018 | +0.006 to +0.030 | $+920.15 | PASSES |
| Lean (bet the side BTC is on now) | 5171 | 72.7% | 72.0% | +0.007 | -0.005 to +0.019 | $+355.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2964 | 37.0% | 32.5% | +0.045 | +0.030 to +0.061 | $+1346.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 562 | 63.0% | 51.4% | +0.116 | +0.077 to +0.155 | $+653.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1876 -> **model is sharper**

## 3:00 left (5271 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5191 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1385.91 | PASSES |
| Lean (bet the side BTC is on now) | 5198 | 75.8% | 75.4% | +0.005 | -0.007 to +0.016 | $+238.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3321 | 32.0% | 27.9% | +0.041 | +0.028 to +0.055 | $+1366.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1688 -> **model is sharper**

## 2:00 left (5310 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4948 | 61.8% | 59.6% | +0.022 | +0.012 to +0.032 | $+1065.75 | PASSES |
| Lean (bet the side BTC is on now) | 4865 | 82.5% | 80.3% | +0.022 | +0.012 to +0.033 | $+1089.72 | PASSES |
| Edge (model beats the ask by 3c+) | 3962 | 21.0% | 19.3% | +0.017 | +0.007 to +0.027 | $+673.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 92.0% | 73.1% | +0.189 | +0.143 to +0.235 | $+261.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1273 -> **market is sharper**

## 1:00 left (5264 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3910 | 49.4% | 46.4% | +0.029 | +0.020 to +0.039 | $+1151.54 | PASSES |
| Lean (bet the side BTC is on now) | 3235 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1585.35 | PASSES |
| Edge (model beats the ask by 3c+) | 4640 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1394.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5524, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5523, bias $-2.77, sd $32.68 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6364 | 3240 | 55% | 57% |
| 60%-70% | 5860 | 3519 | 65% | 70% |
| 70%-80% | 4655 | 3140 | 75% | 83% |
| 80%-90% | 9126 | 4150 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5510 | 25836 | 0.1545 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5558 (5510 with decision logging, v16+)
- Markets with a signal: 1662
- Alerts attempted: 778 · delivered: 762 · delivery failed: 16
- Simulated fills (quote available, size not verified): 199
- Expired alerts: 563 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 676 markets, would have won 461, +629.86 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 290 markets, would have won 234, +807.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 711/762 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5769 · valid comparisons: 5264
- Missing/untrusted: 111 sampling gaps (>6s hole or <20 samples), 356 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.44, worst $359.05
- Coinbase would have named the wrong winner: 120/5264 (2.3%)
- Rounds settling within $10 of the target: 591, wrong winner 114 (19%)
- Rounds settling within $25 of the target: 1447, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2567, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 760 (goal: 300)
- Simulated paper trades: 199 · no-trade (expired/unconfirmed): 561
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 88/199 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -141.12 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 778
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 374/760 | 386 | 0 | +565.85 |
| 10s | 342/760 | 418 | 0 | +499.00 |
| 20s | 291/760 | 469 | 0 | +234.67 |
| 30s | 199/760 | 561 | 0 | -141.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 525 · loops: 866101 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
