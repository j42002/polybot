# polybot report

Updated 2026-12-17 08:37 UTC | 28845 checkpoints logged | 27470 graded | 5870 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5822 settled rounds observed · 810 alerts (794 delivered) · **209 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5557 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 530
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1586 on 5822 rounds -> model sharper
3. **Simulated profit after fees:** -134.93 on 209 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.26 to +0.97
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 209 trades at the live 0.11 coefficient -152.94 · zero fee -20.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 394/794 · 10s 357/794 · 20s 303/794 · 30s 209/794
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 554 runs, stalls over 5s 54/913950 loops, longest BTC price gap 21.8s · checks with no market quote 1264/28573 (book fallback used 10836) · bad close samples 117 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 209/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 209/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 488/793 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 209 tickets at every delay (right 92/209): 5s -204.28 · 10s -210.45 · 20s -204.06 · 30s -134.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 185, of which right 129/185. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5235 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5195 | 66.0% | 65.8% | +0.003 | -0.010 to +0.015 | $+136.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 5198 | 67.9% | 68.0% | -0.001 | -0.013 to +0.012 | $-29.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2562 | 44.2% | 37.8% | +0.064 | +0.047 to +0.081 | $+1642.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 970 | 63.9% | 50.6% | +0.133 | +0.103 to +0.162 | $+1287.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2096 -> **model is sharper**

## 3:30 left (5504 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5451 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+731.46 | PASSES |
| Lean (bet the side BTC is on now) | 5457 | 72.6% | 72.1% | +0.006 | -0.006 to +0.017 | $+300.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3127 | 36.8% | 32.3% | +0.045 | +0.031 to +0.060 | $+1415.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 585 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+691.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5561 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5480 | 66.1% | 63.6% | +0.026 | +0.015 to +0.036 | $+1403.83 | PASSES |
| Lean (bet the side BTC is on now) | 5488 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+245.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3489 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1373.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 200 | 84.0% | 72.1% | +0.119 | +0.067 to +0.170 | $+237.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1688 -> **model is sharper**

## 2:00 left (5611 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5233 | 62.0% | 59.8% | +0.022 | +0.012 to +0.032 | $+1151.10 | PASSES |
| Lean (bet the side BTC is on now) | 5148 | 82.5% | 80.3% | +0.021 | +0.011 to +0.031 | $+1099.28 | PASSES |
| Edge (model beats the ask by 3c+) | 4201 | 21.3% | 19.3% | +0.019 | +0.009 to +0.029 | $+805.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 148 | 92.6% | 72.9% | +0.197 | +0.154 to +0.240 | $+291.47 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1281 -> **model is sharper**

## 1:00 left (5559 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4136 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1147.05 | PASSES |
| Lean (bet the side BTC is on now) | 3433 | 86.8% | 82.0% | +0.049 | +0.037 to +0.060 | $+1666.15 | PASSES |
| Edge (model beats the ask by 3c+) | 4900 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1468.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5836, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5835, bias $-2.76, sd $32.26 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6701 | 3418 | 55% | 57% |
| 60%-70% | 6210 | 3729 | 65% | 70% |
| 70%-80% | 4925 | 3325 | 75% | 83% |
| 80%-90% | 9623 | 4381 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5822 | 27290 | 0.1548 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5870 (5822 with decision logging, v16+)
- Markets with a signal: 1738
- Alerts attempted: 810 · delivered: 794 · delivery failed: 16
- Simulated fills (quote available, size not verified): 209
- Expired alerts: 585 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 713 markets, would have won 489, +683.51 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 300 markets, would have won 242, +830.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 743/794 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6087 · valid comparisons: 5557
- Missing/untrusted: 117 sampling gaps (>6s hole or <20 samples), 375 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.27, worst $359.05
- Coinbase would have named the wrong winner: 125/5557 (2.2%)
- Rounds settling within $10 of the target: 627, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1534, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2714, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 793 (goal: 300)
- Simulated paper trades: 209 · no-trade (expired/unconfirmed): 584
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/209 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -134.93 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 810
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 394/793 | 399 | 0 | +610.29 |
| 10s | 357/793 | 436 | 0 | +502.49 |
| 20s | 303/793 | 490 | 0 | +227.19 |
| 30s | 209/793 | 584 | 0 | -134.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 554 · loops: 913950 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
