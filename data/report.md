# polybot report

Updated 2026-12-07 15:14 UTC | 16259 checkpoints logged | 15667 graded | 3311 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3263 settled rounds observed · 499 alerts (492 delivered) · **127 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3119 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 263
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1584 on 3263 rounds -> model sharper
3. **Simulated profit after fees:** -166.48 on 127 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.32 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 127 trades at the live 0.11 coefficient -177.33 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 223/492 · 10s 210/492 · 20s 176/492 · 30s 127/492
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 308 runs, stalls over 5s 24/508126 loops, longest BTC price gap 21.8s · checks with no market quote 480/15987 (book fallback used 6105) · bad close samples 66 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 127/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 127/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 296/491 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 127 tickets at every delay (right 53/127): 5s -185.64 · 10s -190.84 · 20s -175.54 · 30s -166.48. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 96, of which right 67/96. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3000 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2963 | 66.9% | 65.4% | +0.015 | -0.002 to +0.031 | $+433.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 2966 | 68.0% | 67.7% | +0.003 | -0.013 to +0.020 | $+102.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1541 | 45.4% | 38.6% | +0.068 | +0.046 to +0.090 | $+1049.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 630 | 63.2% | 50.7% | +0.125 | +0.088 to +0.162 | $+787.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2105 -> **model is sharper**

## 3:30 left (3163 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3115 | 66.0% | 64.4% | +0.016 | +0.001 to +0.031 | $+503.28 | PASSES |
| Lean (bet the side BTC is on now) | 3121 | 72.6% | 71.8% | +0.009 | -0.007 to +0.024 | $+268.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1829 | 37.7% | 33.2% | +0.045 | +0.026 to +0.064 | $+824.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 351 | 62.1% | 51.4% | +0.107 | +0.058 to +0.156 | $+376.04 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1834 vs market 0.1872 -> **model is sharper**

## 3:00 left (3186 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3123 | 67.2% | 64.0% | +0.032 | +0.018 to +0.046 | $+990.87 | PASSES |
| Lean (bet the side BTC is on now) | 3127 | 75.8% | 75.4% | +0.004 | -0.010 to +0.018 | $+121.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2028 | 31.8% | 28.3% | +0.035 | +0.018 to +0.052 | $+708.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 130 | 86.9% | 72.1% | +0.148 | +0.089 to +0.207 | $+192.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1665 -> **model is sharper**

## 2:00 left (3182 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2933 | 60.7% | 59.2% | +0.014 | +0.001 to +0.027 | $+423.91 | PASSES |
| Lean (bet the side BTC is on now) | 2873 | 82.1% | 80.3% | +0.018 | +0.005 to +0.031 | $+518.23 | PASSES |
| Edge (model beats the ask by 3c+) | 2400 | 20.6% | 19.3% | +0.013 | +0.000 to +0.027 | $+323.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1275 -> **market is sharper**

## 1:00 left (3136 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2295 | 49.0% | 45.9% | +0.031 | +0.018 to +0.043 | $+707.54 | PASSES |
| Lean (bet the side BTC is on now) | 1877 | 86.4% | 81.5% | +0.049 | +0.034 to +0.064 | $+922.43 | PASSES |
| Edge (model beats the ask by 3c+) | 2766 | 14.6% | 11.7% | +0.030 | +0.020 to +0.039 | $+824.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3280, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3279, bias $-4.70, sd $38.25 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3821 | 1937 | 55% | 57% |
| 60%-70% | 3435 | 2076 | 65% | 71% |
| 70%-80% | 2827 | 1879 | 75% | 82% |
| 80%-90% | 5573 | 2471 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3263 | 15487 | 0.1547 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3311 (3263 with decision logging, v16+)
- Markets with a signal: 1080
- Alerts attempted: 499 · delivered: 492 · delivery failed: 7
- Simulated fills (quote available, size not verified): 127
- Expired alerts: 365 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 424 markets, would have won 286, +351.00 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 213 markets, would have won 169, +574.16 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 452/492 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3382 · valid comparisons: 3119
- Missing/untrusted: 66 sampling gaps (>6s hole or <20 samples), 165 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.18, typical gap $8.49, worst $359.05
- Coinbase would have named the wrong winner: 88/3119 (2.8%)
- Rounds settling within $10 of the target: 328, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 823, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1444, wrong winner 88 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 491 (goal: 300)
- Simulated paper trades: 127 · no-trade (expired/unconfirmed): 364
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 53/127 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -166.48 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 499
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 223/491 | 268 | 0 | +226.87 |
| 10s | 210/491 | 281 | 0 | +190.08 |
| 20s | 176/491 | 315 | 0 | +2.55 |
| 30s | 127/491 | 364 | 0 | -166.48 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 308 · loops: 508126 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
