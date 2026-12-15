# polybot report

Updated 2026-12-15 01:34 UTC | 25915 checkpoints logged | 24604 graded | 5267 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5219 settled rounds observed · 748 alerts (733 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4990 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 460
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1585 on 5219 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 351/733 · 10s 322/733 · 20s 276/733 · 30s 192/733
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 496 runs, stalls over 5s 50/818260 loops, longest BTC price gap 21.8s · checks with no market quote 1198/25643 (book fallback used 9613) · bad close samples 104 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 447/731 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 158, of which right 108/158. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4667 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4627 | 66.1% | 65.6% | +0.005 | -0.008 to +0.018 | $+222.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 4630 | 67.8% | 67.8% | +0.000 | -0.013 to +0.013 | $+12.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2303 | 44.8% | 38.1% | +0.067 | +0.048 to +0.085 | $+1533.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 884 | 63.5% | 50.6% | +0.128 | +0.097 to +0.159 | $+1132.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2102 -> **model is sharper**

## 3:30 left (4931 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4879 | 66.2% | 64.5% | +0.018 | +0.006 to +0.030 | $+872.27 | PASSES |
| Lean (bet the side BTC is on now) | 4885 | 72.5% | 71.9% | +0.006 | -0.006 to +0.018 | $+299.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2804 | 37.5% | 32.8% | +0.047 | +0.032 to +0.063 | $+1331.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 545 | 62.8% | 51.5% | +0.112 | +0.073 to +0.152 | $+612.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1881 -> **model is sharper**

## 3:00 left (4985 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4908 | 66.3% | 63.5% | +0.028 | +0.017 to +0.040 | $+1382.01 | PASSES |
| Lean (bet the side BTC is on now) | 4915 | 75.7% | 75.3% | +0.004 | -0.007 to +0.016 | $+202.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3132 | 32.4% | 28.1% | +0.043 | +0.029 to +0.056 | $+1331.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1690 -> **model is sharper**

## 2:00 left (5031 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4686 | 61.7% | 59.4% | +0.023 | +0.012 to +0.033 | $+1062.12 | PASSES |
| Lean (bet the side BTC is on now) | 4607 | 82.6% | 80.3% | +0.023 | +0.013 to +0.034 | $+1076.68 | PASSES |
| Edge (model beats the ask by 3c+) | 3753 | 21.1% | 19.4% | +0.018 | +0.007 to +0.028 | $+659.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 128 | 92.2% | 73.1% | +0.191 | +0.144 to +0.238 | $+244.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1273 -> **market is sharper**

## 1:00 left (4990 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3704 | 49.6% | 46.5% | +0.031 | +0.021 to +0.041 | $+1142.99 | PASSES |
| Lean (bet the side BTC is on now) | 3063 | 86.9% | 81.7% | +0.052 | +0.040 to +0.063 | $+1582.61 | PASSES |
| Edge (model beats the ask by 3c+) | 4391 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1295.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5233, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5232, bias $-2.88, sd $32.96 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6011 | 3065 | 55% | 57% |
| 60%-70% | 5526 | 3330 | 65% | 70% |
| 70%-80% | 4407 | 2964 | 75% | 83% |
| 80%-90% | 8649 | 3932 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5219 | 24424 | 0.1545 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5267 (5219 with decision logging, v16+)
- Markets with a signal: 1586
- Alerts attempted: 748 · delivered: 733 · delivery failed: 15
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 541 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 639 markets, would have won 435, +571.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 280 markets, would have won 224, +762.49 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 682/733 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5450 · valid comparisons: 4990
- Missing/untrusted: 104 sampling gaps (>6s hole or <20 samples), 318 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.89, typical gap $7.59, worst $359.05
- Coinbase would have named the wrong winner: 119/4990 (2.4%)
- Rounds settling within $10 of the target: 563, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1387, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2447, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 731 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 539
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 748
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 350/731 | 381 | 0 | +446.58 |
| 10s | 321/731 | 410 | 0 | +408.34 |
| 20s | 275/731 | 456 | 0 | +177.27 |
| 30s | 192/731 | 539 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 496 · loops: 818260 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
