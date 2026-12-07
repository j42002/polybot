# polybot report

Updated 2026-12-07 04:48 UTC | 15685 checkpoints logged | 15098 graded | 3193 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3145 settled rounds observed · 482 alerts (475 delivered) · **123 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 85/3008 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 253
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1583 on 3145 rounds -> model sharper
3. **Simulated profit after fees:** -174.30 on 123 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 123 trades at the live 0.11 coefficient -184.81 · zero fee -107.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 214/475 · 10s 201/475 · 20s 171/475 · 30s 123/475
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 297 runs, stalls over 5s 23/489977 loops, longest BTC price gap 21.8s · checks with no market quote 476/15413 (book fallback used 5965) · bad close samples 63 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 123/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 123/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 285/474 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 123 tickets at every delay (right 51/123): 5s -190.29 · 10s -195.49 · 20s -180.24 · 30s -174.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 91, of which right 62/91. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2885 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2848 | 66.9% | 65.4% | +0.015 | -0.001 to +0.032 | $+436.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 2851 | 68.1% | 67.6% | +0.006 | -0.011 to +0.022 | $+158.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1479 | 45.5% | 38.9% | +0.066 | +0.043 to +0.089 | $+978.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 613 | 62.8% | 50.7% | +0.121 | +0.083 to +0.159 | $+744.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2101 -> **model is sharper**

## 3:30 left (3047 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2999 | 66.0% | 64.3% | +0.017 | +0.002 to +0.032 | $+510.72 | PASSES |
| Lean (bet the side BTC is on now) | 3005 | 72.7% | 71.7% | +0.010 | -0.005 to +0.026 | $+311.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1755 | 37.9% | 33.4% | +0.045 | +0.025 to +0.065 | $+792.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 338 | 62.1% | 51.3% | +0.108 | +0.058 to +0.159 | $+366.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1834 vs market 0.1873 -> **model is sharper**

## 3:00 left (3072 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3011 | 67.3% | 64.0% | +0.033 | +0.018 to +0.047 | $+991.36 | PASSES |
| Lean (bet the side BTC is on now) | 3015 | 76.0% | 75.3% | +0.006 | -0.008 to +0.021 | $+194.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1949 | 31.9% | 28.5% | +0.034 | +0.016 to +0.051 | $+657.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 87.4% | 72.1% | +0.153 | +0.094 to +0.212 | $+194.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1663 -> **model is sharper**

## 2:00 left (3069 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2829 | 60.7% | 59.3% | +0.014 | +0.001 to +0.028 | $+404.97 | PASSES |
| Lean (bet the side BTC is on now) | 2774 | 82.1% | 80.3% | +0.018 | +0.005 to +0.032 | $+501.92 | PASSES |
| Edge (model beats the ask by 3c+) | 2311 | 20.8% | 19.4% | +0.013 | +0.000 to +0.027 | $+310.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1277 -> **market is sharper**

## 1:00 left (3025 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2207 | 49.1% | 45.9% | +0.032 | +0.020 to +0.045 | $+713.77 | PASSES |
| Lean (bet the side BTC is on now) | 1808 | 86.4% | 81.4% | +0.050 | +0.035 to +0.066 | $+909.16 | PASSES |
| Edge (model beats the ask by 3c+) | 2662 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+790.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3162, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3161, bias $-4.75, sd $38.52 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3682 | 1863 | 55% | 57% |
| 60%-70% | 3309 | 2000 | 65% | 71% |
| 70%-80% | 2721 | 1808 | 75% | 82% |
| 80%-90% | 5375 | 2386 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3145 | 14918 | 0.1547 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3193 (3145 with decision logging, v16+)
- Markets with a signal: 1050
- Alerts attempted: 482 · delivered: 475 · delivery failed: 7
- Simulated fills (quote available, size not verified): 123
- Expired alerts: 352 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 412 markets, would have won 278, +335.01 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 211 markets, would have won 167, +568.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 435/475 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3261 · valid comparisons: 3008
- Missing/untrusted: 63 sampling gaps (>6s hole or <20 samples), 158 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.23, typical gap $8.59, worst $359.05
- Coinbase would have named the wrong winner: 85/3008 (2.8%)
- Rounds settling within $10 of the target: 320, wrong winner 79 (25%)
- Rounds settling within $25 of the target: 803, wrong winner 85 (11%)
- Rounds settling within $50 of the target: 1401, wrong winner 85 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 473 (goal: 300)
- Simulated paper trades: 123 · no-trade (expired/unconfirmed): 350
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/123 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -174.30 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 482
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 214/473 | 259 | 0 | +154.52 |
| 10s | 201/473 | 272 | 0 | +117.73 |
| 20s | 171/473 | 302 | 0 | -17.88 |
| 30s | 123/473 | 350 | 0 | -174.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 297 · loops: 489977 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
