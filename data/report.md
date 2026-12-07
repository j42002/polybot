# polybot report

Updated 2026-12-07 10:29 UTC | 16000 checkpoints logged | 15412 graded | 3258 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3210 settled rounds observed · 493 alerts (486 delivered) · **126 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3070 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 257
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 3210 rounds -> model sharper
3. **Simulated profit after fees:** -180.91 on 126 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 126 trades at the live 0.11 coefficient -191.67 · zero fee -112.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 222/486 · 10s 209/486 · 20s 175/486 · 30s 126/486
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 303 runs, stalls over 5s 23/499877 loops, longest BTC price gap 21.8s · checks with no market quote 476/15728 (book fallback used 5988) · bad close samples 64 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 126/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 126/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 294/485 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 126 tickets at every delay (right 52/126): 5s -196.87 · 10s -202.07 · 20s -186.77 · 30s -180.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 96, of which right 67/96. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2949 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2912 | 66.9% | 65.4% | +0.015 | -0.002 to +0.032 | $+436.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 2915 | 68.0% | 67.6% | +0.004 | -0.012 to +0.021 | $+125.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1513 | 45.7% | 38.8% | +0.068 | +0.046 to +0.091 | $+1036.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 626 | 63.1% | 50.7% | +0.124 | +0.087 to +0.162 | $+779.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2106 -> **model is sharper**

## 3:30 left (3111 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3063 | 66.0% | 64.3% | +0.017 | +0.002 to +0.032 | $+520.26 | PASSES |
| Lean (bet the side BTC is on now) | 3069 | 72.7% | 71.7% | +0.010 | -0.006 to +0.025 | $+299.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1790 | 37.9% | 33.3% | +0.046 | +0.027 to +0.066 | $+828.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 344 | 62.5% | 51.3% | +0.112 | +0.063 to +0.162 | $+385.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1833 vs market 0.1873 -> **model is sharper**

## 3:00 left (3135 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3073 | 67.2% | 64.0% | +0.032 | +0.018 to +0.047 | $+994.64 | PASSES |
| Lean (bet the side BTC is on now) | 3077 | 76.0% | 75.4% | +0.006 | -0.009 to +0.020 | $+179.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1990 | 31.8% | 28.4% | +0.034 | +0.017 to +0.051 | $+677.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 128 | 87.5% | 72.1% | +0.154 | +0.095 to +0.212 | $+196.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1663 -> **model is sharper**

## 2:00 left (3131 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2886 | 60.7% | 59.3% | +0.014 | +0.001 to +0.027 | $+402.95 | PASSES |
| Lean (bet the side BTC is on now) | 2829 | 82.0% | 80.3% | +0.017 | +0.004 to +0.031 | $+486.13 | PASSES |
| Edge (model beats the ask by 3c+) | 2362 | 20.7% | 19.3% | +0.013 | -0.000 to +0.026 | $+309.73 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1284 vs market 0.1279 -> **market is sharper**

## 1:00 left (3086 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2258 | 49.2% | 45.9% | +0.032 | +0.020 to +0.045 | $+730.89 | PASSES |
| Lean (bet the side BTC is on now) | 1846 | 86.5% | 81.5% | +0.050 | +0.035 to +0.065 | $+922.61 | PASSES |
| Edge (model beats the ask by 3c+) | 2720 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+809.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0824 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3227, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3226, bias $-4.81, sd $38.35 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3766 | 1904 | 55% | 57% |
| 60%-70% | 3380 | 2044 | 65% | 71% |
| 70%-80% | 2783 | 1851 | 75% | 82% |
| 80%-90% | 5472 | 2430 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3210 | 15232 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3258 (3210 with decision logging, v16+)
- Markets with a signal: 1069
- Alerts attempted: 493 · delivered: 486 · delivery failed: 7
- Simulated fills (quote available, size not verified): 126
- Expired alerts: 360 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 420 markets, would have won 284, +353.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 212 markets, would have won 168, +571.17 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 446/486 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3327 · valid comparisons: 3070
- Missing/untrusted: 64 sampling gaps (>6s hole or <20 samples), 161 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.25, typical gap $8.53, worst $359.05
- Coinbase would have named the wrong winner: 88/3070 (2.9%)
- Rounds settling within $10 of the target: 326, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 815, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1428, wrong winner 88 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 485 (goal: 300)
- Simulated paper trades: 126 · no-trade (expired/unconfirmed): 359
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/126 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -180.91 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 493
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 222/485 | 263 | 0 | +215.64 |
| 10s | 209/485 | 276 | 0 | +178.85 |
| 20s | 175/485 | 310 | 0 | -8.68 |
| 30s | 126/485 | 359 | 0 | -180.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 303 · loops: 499877 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
