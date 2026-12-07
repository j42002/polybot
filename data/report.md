# polybot report

Updated 2026-12-07 14:17 UTC | 16206 checkpoints logged | 15612 graded | 3300 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3252 settled rounds observed · 499 alerts (492 delivered) · **127 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3108 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 263
2. **Model vs market accuracy (Brier, lower is better):** model 0.1549 vs market 0.1585 on 3252 rounds -> model sharper
3. **Simulated profit after fees:** -166.48 on 127 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.32 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 127 trades at the live 0.11 coefficient -177.33 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 223/492 · 10s 210/492 · 20s 176/492 · 30s 127/492
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 307 runs, stalls over 5s 24/506476 loops, longest BTC price gap 21.8s · checks with no market quote 480/15934 (book fallback used 6082) · bad close samples 66 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 127/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 127/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 296/491 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 127 tickets at every delay (right 53/127): 5s -185.64 · 10s -190.84 · 20s -175.54 · 30s -166.48. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 96, of which right 67/96. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2989 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2952 | 66.8% | 65.4% | +0.014 | -0.002 to +0.031 | $+419.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 2955 | 68.0% | 67.6% | +0.004 | -0.013 to +0.020 | $+107.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1533 | 45.6% | 38.7% | +0.069 | +0.047 to +0.091 | $+1056.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 629 | 63.1% | 50.7% | +0.124 | +0.087 to +0.162 | $+781.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2108 -> **model is sharper**

## 3:30 left (3152 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3104 | 66.0% | 64.4% | +0.017 | +0.002 to +0.032 | $+520.88 | PASSES |
| Lean (bet the side BTC is on now) | 3110 | 72.6% | 71.7% | +0.009 | -0.007 to +0.024 | $+266.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1821 | 37.7% | 33.2% | +0.044 | +0.025 to +0.064 | $+809.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 350 | 62.0% | 51.3% | +0.107 | +0.057 to +0.156 | $+373.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1835 vs market 0.1872 -> **model is sharper**

## 3:00 left (3175 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3113 | 67.2% | 64.0% | +0.032 | +0.018 to +0.046 | $+990.49 | PASSES |
| Lean (bet the side BTC is on now) | 3117 | 75.8% | 75.4% | +0.004 | -0.010 to +0.018 | $+129.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2019 | 31.8% | 28.4% | +0.035 | +0.018 to +0.052 | $+700.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 130 | 86.9% | 72.1% | +0.148 | +0.089 to +0.207 | $+192.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1667 -> **model is sharper**

## 2:00 left (3171 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2925 | 60.7% | 59.3% | +0.015 | +0.002 to +0.028 | $+425.76 | PASSES |
| Lean (bet the side BTC is on now) | 2865 | 82.1% | 80.3% | +0.018 | +0.005 to +0.031 | $+511.34 | PASSES |
| Edge (model beats the ask by 3c+) | 2391 | 20.7% | 19.3% | +0.014 | +0.001 to +0.027 | $+329.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1284 vs market 0.1279 -> **market is sharper**

## 1:00 left (3125 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2287 | 49.1% | 46.0% | +0.031 | +0.019 to +0.044 | $+718.72 | PASSES |
| Lean (bet the side BTC is on now) | 1872 | 86.4% | 81.5% | +0.050 | +0.034 to +0.065 | $+928.96 | PASSES |
| Edge (model beats the ask by 3c+) | 2756 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+818.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3269, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3268, bias $-4.71, sd $38.27 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3816 | 1933 | 55% | 57% |
| 60%-70% | 3427 | 2072 | 65% | 71% |
| 70%-80% | 2816 | 1872 | 75% | 82% |
| 80%-90% | 5542 | 2461 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3252 | 15432 | 0.1549 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3300 (3252 with decision logging, v16+)
- Markets with a signal: 1078
- Alerts attempted: 499 · delivered: 492 · delivery failed: 7
- Simulated fills (quote available, size not verified): 127
- Expired alerts: 365 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 423 markets, would have won 285, +345.23 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 213 markets, would have won 169, +574.16 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 452/492 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3371 · valid comparisons: 3108
- Missing/untrusted: 66 sampling gaps (>6s hole or <20 samples), 165 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.19, typical gap $8.51, worst $359.05
- Coinbase would have named the wrong winner: 88/3108 (2.8%)
- Rounds settling within $10 of the target: 328, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 822, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1442, wrong winner 88 (6%)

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

- Runs: 307 · loops: 506476 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
