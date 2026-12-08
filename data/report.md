# polybot report

Updated 2026-12-08 22:32 UTC | 17981 checkpoints logged | 17319 graded | 3664 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3616 settled rounds observed · 537 alerts (530 delivered) · **141 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3454 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 291
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1583 on 3616 rounds -> model sharper
3. **Simulated profit after fees:** -184.34 on 141 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.25 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 141 trades at the live 0.11 coefficient -196.46 · zero fee -107.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 247/530 · 10s 231/530 · 20s 195/530 · 30s 141/530
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 341 runs, stalls over 5s 32/562562 loops, longest BTC price gap 21.8s · checks with no market quote 550/17709 (book fallback used 6802) · bad close samples 72 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 141/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 141/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 319/529 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 141 tickets at every delay (right 58/141): 5s -218.64 · 10s -223.70 · 20s -208.40 · 30s -184.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 106, of which right 75/106. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3305 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3268 | 66.6% | 65.5% | +0.011 | -0.005 to +0.027 | $+362.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 3271 | 67.9% | 67.7% | +0.003 | -0.013 to +0.018 | $+84.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1662 | 45.1% | 38.2% | +0.068 | +0.047 to +0.090 | $+1133.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 665 | 62.9% | 50.5% | +0.124 | +0.087 to +0.160 | $+823.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2113 -> **model is sharper**

## 3:30 left (3502 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3454 | 66.5% | 64.5% | +0.020 | +0.006 to +0.034 | $+690.16 | PASSES |
| Lean (bet the side BTC is on now) | 3460 | 72.8% | 71.8% | +0.010 | -0.004 to +0.025 | $+359.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2010 | 37.5% | 32.9% | +0.045 | +0.027 to +0.064 | $+911.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 383 | 62.4% | 51.5% | +0.109 | +0.062 to +0.156 | $+417.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1868 -> **model is sharper**

## 3:00 left (3525 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3461 | 67.0% | 64.1% | +0.030 | +0.016 to +0.043 | $+1027.81 | PASSES |
| Lean (bet the side BTC is on now) | 3465 | 75.7% | 75.4% | +0.003 | -0.010 to +0.017 | $+107.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2231 | 31.5% | 28.0% | +0.035 | +0.019 to +0.051 | $+780.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 139 | 87.1% | 72.1% | +0.149 | +0.092 to +0.206 | $+207.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1671 -> **model is sharper**

## 2:00 left (3519 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3244 | 61.0% | 59.1% | +0.018 | +0.006 to +0.031 | $+597.85 | PASSES |
| Lean (bet the side BTC is on now) | 3180 | 82.1% | 80.2% | +0.019 | +0.007 to +0.032 | $+609.80 | PASSES |
| Edge (model beats the ask by 3c+) | 2652 | 20.7% | 19.2% | +0.015 | +0.003 to +0.027 | $+396.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 89.8% | 72.9% | +0.169 | +0.104 to +0.233 | $+148.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1273 -> **market is sharper**

## 1:00 left (3468 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2544 | 49.5% | 46.1% | +0.033 | +0.022 to +0.045 | $+849.74 | PASSES |
| Lean (bet the side BTC is on now) | 2082 | 86.4% | 81.4% | +0.050 | +0.036 to +0.064 | $+1038.77 | PASSES |
| Edge (model beats the ask by 3c+) | 3052 | 14.6% | 11.7% | +0.030 | +0.021 to +0.039 | $+903.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0880 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3633, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3632, bias $-4.36, sd $37.04 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4273 | 2156 | 55% | 57% |
| 60%-70% | 3803 | 2299 | 65% | 70% |
| 70%-80% | 3092 | 2068 | 75% | 82% |
| 80%-90% | 6140 | 2733 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3616 | 17139 | 0.1547 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3664 (3616 with decision logging, v16+)
- Markets with a signal: 1156
- Alerts attempted: 537 · delivered: 530 · delivery failed: 7
- Simulated fills (quote available, size not verified): 141
- Expired alerts: 389 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 462 markets, would have won 313, +405.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 489/530 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3745 · valid comparisons: 3454
- Missing/untrusted: 72 sampling gaps (>6s hole or <20 samples), 187 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.75, typical gap $8.23, worst $359.05
- Coinbase would have named the wrong winner: 91/3454 (2.6%)
- Rounds settling within $10 of the target: 359, wrong winner 85 (24%)
- Rounds settling within $25 of the target: 898, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1586, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 529 (goal: 300)
- Simulated paper trades: 141 · no-trade (expired/unconfirmed): 388
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/141 = 41% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -184.34 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 537
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 247/529 | 282 | 0 | +245.02 |
| 10s | 231/529 | 298 | 0 | +187.04 |
| 20s | 195/529 | 334 | 0 | +20.50 |
| 30s | 141/529 | 388 | 0 | -184.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 341 · loops: 562562 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
