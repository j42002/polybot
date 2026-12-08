# polybot report

Updated 2026-12-08 16:51 UTC | 17670 checkpoints logged | 17023 graded | 3600 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3552 settled rounds observed · 531 alerts (524 delivered) · **140 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3393 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 286
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1580 on 3552 rounds -> model sharper
3. **Simulated profit after fees:** -173.78 on 140 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.19 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 140 trades at the live 0.11 coefficient -185.81 · zero fee -97.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 242/524 · 10s 227/524 · 20s 191/524 · 30s 140/524
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 335 runs, stalls over 5s 31/552665 loops, longest BTC price gap 21.8s · checks with no market quote 533/17398 (book fallback used 6673) · bad close samples 72 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 140/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 140/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 315/523 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 140 tickets at every delay (right 58/140): 5s -208.08 · 10s -213.14 · 20s -197.84 · 30s -173.78. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 102, of which right 71/102. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3249 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3212 | 66.7% | 65.5% | +0.012 | -0.004 to +0.027 | $+369.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 3215 | 68.0% | 67.7% | +0.003 | -0.013 to +0.019 | $+98.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1645 | 45.1% | 38.3% | +0.068 | +0.046 to +0.089 | $+1113.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 662 | 62.8% | 50.5% | +0.123 | +0.087 to +0.160 | $+816.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2108 -> **model is sharper**

## 3:30 left (3443 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3395 | 66.5% | 64.5% | +0.020 | +0.006 to +0.034 | $+680.22 | PASSES |
| Lean (bet the side BTC is on now) | 3401 | 72.9% | 71.8% | +0.011 | -0.003 to +0.026 | $+379.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1984 | 37.4% | 32.9% | +0.045 | +0.027 to +0.064 | $+899.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 379 | 62.5% | 51.4% | +0.111 | +0.064 to +0.159 | $+422.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1865 -> **model is sharper**

## 3:00 left (3465 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3401 | 67.1% | 64.1% | +0.031 | +0.017 to +0.044 | $+1043.88 | PASSES |
| Lean (bet the side BTC is on now) | 3405 | 75.8% | 75.5% | +0.003 | -0.011 to +0.017 | $+104.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2203 | 31.7% | 28.1% | +0.036 | +0.020 to +0.053 | $+798.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 87.7% | 72.1% | +0.156 | +0.100 to +0.212 | $+215.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1668 -> **model is sharper**

## 2:00 left (3458 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3186 | 60.9% | 59.2% | +0.017 | +0.005 to +0.030 | $+543.22 | PASSES |
| Lean (bet the side BTC is on now) | 3123 | 82.2% | 80.2% | +0.020 | +0.007 to +0.032 | $+611.06 | PASSES |
| Edge (model beats the ask by 3c+) | 2607 | 20.7% | 19.2% | +0.015 | +0.002 to +0.027 | $+381.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 89.8% | 72.9% | +0.169 | +0.104 to +0.233 | $+148.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1270 -> **market is sharper**

## 1:00 left (3408 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2502 | 49.4% | 46.1% | +0.032 | +0.020 to +0.044 | $+811.30 | PASSES |
| Lean (bet the side BTC is on now) | 2045 | 86.4% | 81.3% | +0.050 | +0.036 to +0.065 | $+1029.17 | PASSES |
| Edge (model beats the ask by 3c+) | 2999 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+897.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3569, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3568, bias $-4.45, sd $37.27 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4197 | 2116 | 55% | 57% |
| 60%-70% | 3728 | 2254 | 65% | 71% |
| 70%-80% | 3045 | 2033 | 75% | 82% |
| 80%-90% | 6042 | 2681 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3552 | 16843 | 0.1544 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3600 (3552 with decision logging, v16+)
- Markets with a signal: 1149
- Alerts attempted: 531 · delivered: 524 · delivery failed: 7
- Simulated fills (quote available, size not verified): 140
- Expired alerts: 384 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 461 markets, would have won 313, +413.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 483/524 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3679 · valid comparisons: 3393
- Missing/untrusted: 72 sampling gaps (>6s hole or <20 samples), 182 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.81, typical gap $8.28, worst $359.05
- Coinbase would have named the wrong winner: 90/3393 (2.7%)
- Rounds settling within $10 of the target: 351, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 881, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1560, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 523 (goal: 300)
- Simulated paper trades: 140 · no-trade (expired/unconfirmed): 383
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/140 = 41% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -173.78 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 531
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 242/523 | 281 | 0 | +219.63 |
| 10s | 227/523 | 296 | 0 | +168.79 |
| 20s | 191/523 | 332 | 0 | +2.25 |
| 30s | 140/523 | 383 | 0 | -173.78 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 335 · loops: 552665 · loops over 5s: 31 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
