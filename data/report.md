# polybot report

Updated 2026-12-06 14:35 UTC | 14903 checkpoints logged | 14338 graded | 3033 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2985 settled rounds observed · 460 alerts (453 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2881 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 215
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1590 on 2985 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/453 · 10s 196/453 · 20s 167/453 · 30s 122/453
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 282 runs, stalls over 5s 23/465227 loops, longest BTC price gap 21.8s · checks with no market quote 452/14631 (book fallback used 5815) · bad close samples 59 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 268/452 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2739 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2727 | 66.7% | 65.4% | +0.013 | -0.004 to +0.030 | $+359.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 2730 | 67.9% | 67.6% | +0.003 | -0.014 to +0.020 | $+88.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1412 | 45.6% | 39.0% | +0.066 | +0.043 to +0.090 | $+936.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 593 | 62.2% | 50.7% | +0.115 | +0.076 to +0.154 | $+681.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2108 -> **model is sharper**

## 3:30 left (2895 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2874 | 65.7% | 64.3% | +0.014 | -0.002 to +0.030 | $+395.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 2880 | 72.5% | 71.7% | +0.008 | -0.007 to +0.024 | $+243.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1680 | 37.9% | 33.4% | +0.044 | +0.024 to +0.065 | $+745.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 324 | 61.4% | 51.3% | +0.101 | +0.050 to +0.153 | $+328.66 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1888 -> **model is sharper**

## 3:00 left (2919 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2884 | 67.1% | 63.8% | +0.033 | +0.019 to +0.048 | $+961.26 | PASSES |
| Lean (bet the side BTC is on now) | 2888 | 75.8% | 75.2% | +0.006 | -0.009 to +0.020 | $+160.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1867 | 32.4% | 28.7% | +0.037 | +0.019 to +0.055 | $+696.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1681 -> **model is sharper**

## 2:00 left (2913 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2708 | 60.9% | 59.4% | +0.015 | +0.002 to +0.029 | $+415.27 | PASSES |
| Lean (bet the side BTC is on now) | 2658 | 81.9% | 80.1% | +0.018 | +0.004 to +0.032 | $+486.17 | PASSES |
| Edge (model beats the ask by 3c+) | 2208 | 20.8% | 19.7% | +0.012 | -0.002 to +0.025 | $+259.21 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1279 -> **market is sharper**

## 1:00 left (2872 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2115 | 49.6% | 46.3% | +0.033 | +0.020 to +0.046 | $+699.49 | PASSES |
| Lean (bet the side BTC is on now) | 1741 | 86.4% | 81.5% | +0.049 | +0.033 to +0.065 | $+854.01 | PASSES |
| Edge (model beats the ask by 3c+) | 2547 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+705.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3028, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=3027, bias $-4.98, sd $38.87 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3498 | 1777 | 55% | 57% |
| 60%-70% | 3157 | 1904 | 65% | 71% |
| 70%-80% | 2593 | 1720 | 75% | 82% |
| 80%-90% | 5079 | 2258 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2985 | 14158 | 0.1556 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3033 (2985 with decision logging, v16+)
- Markets with a signal: 1013
- Alerts attempted: 460 · delivered: 453 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 331 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 402 markets, would have won 269, +306.39 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 203 markets, would have won 160, +540.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 414/453 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3096 · valid comparisons: 2881
- Missing/untrusted: 59 sampling gaps (>6s hole or <20 samples), 148 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.35, typical gap $8.74, worst $359.05
- Coinbase would have named the wrong winner: 83/2881 (2.9%)
- Rounds settling within $10 of the target: 314, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 778, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1363, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 452 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 330
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 460
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/452 | 244 | 0 | +157.10 |
| 10s | 196/452 | 256 | 0 | +125.36 |
| 20s | 167/452 | 285 | 0 | +0.52 |
| 30s | 122/452 | 330 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 282 · loops: 465227 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
