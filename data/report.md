# polybot report

Updated 2026-12-08 01:40 UTC | 16834 checkpoints logged | 16219 graded | 3430 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3382 settled rounds observed · 515 alerts (508 delivered) · **132 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3231 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 272
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1582 on 3382 rounds -> model sharper
3. **Simulated profit after fees:** -176.12 on 132 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.30 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 132 trades at the live 0.11 coefficient -187.40 · zero fee -104.78. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 232/508 · 10s 217/508 · 20s 182/508 · 30s 132/508
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 319 runs, stalls over 5s 24/526276 loops, longest BTC price gap 21.8s · checks with no market quote 502/16562 (book fallback used 6334) · bad close samples 69 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 132/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 132/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 306/507 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 132 tickets at every delay (right 55/132): 5s -195.35 · 10s -200.48 · 20s -185.18 · 30s -176.12. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 100, of which right 70/100. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3101 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3064 | 66.5% | 65.4% | +0.011 | -0.005 to +0.028 | $+348.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 3067 | 67.8% | 67.6% | +0.001 | -0.015 to +0.018 | $+42.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1583 | 45.4% | 38.5% | +0.069 | +0.047 to +0.091 | $+1088.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 647 | 62.9% | 50.6% | +0.123 | +0.087 to +0.160 | $+798.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2110 -> **model is sharper**

## 3:30 left (3276 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3228 | 66.4% | 64.5% | +0.019 | +0.005 to +0.034 | $+629.08 | PASSES |
| Lean (bet the side BTC is on now) | 3234 | 72.9% | 71.8% | +0.011 | -0.003 to +0.026 | $+367.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1892 | 37.7% | 33.1% | +0.046 | +0.027 to +0.065 | $+877.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 363 | 62.8% | 51.5% | +0.113 | +0.065 to +0.162 | $+411.42 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1866 -> **model is sharper**

## 3:00 left (3299 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3235 | 67.3% | 64.2% | +0.031 | +0.017 to +0.045 | $+1001.86 | PASSES |
| Lean (bet the side BTC is on now) | 3239 | 75.9% | 75.5% | +0.005 | -0.010 to +0.019 | $+146.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2105 | 31.5% | 28.1% | +0.034 | +0.018 to +0.051 | $+725.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 87.2% | 72.2% | +0.151 | +0.093 to +0.208 | $+200.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1639 vs market 0.1660 -> **model is sharper**

## 2:00 left (3295 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3037 | 60.6% | 59.1% | +0.015 | +0.002 to +0.027 | $+440.44 | PASSES |
| Lean (bet the side BTC is on now) | 2975 | 81.9% | 80.3% | +0.016 | +0.003 to +0.029 | $+485.83 | PASSES |
| Edge (model beats the ask by 3c+) | 2489 | 20.7% | 19.2% | +0.014 | +0.002 to +0.027 | $+359.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1276 -> **market is sharper**

## 1:00 left (3248 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2376 | 49.2% | 45.8% | +0.034 | +0.021 to +0.046 | $+802.63 | PASSES |
| Lean (bet the side BTC is on now) | 1941 | 86.3% | 81.3% | +0.050 | +0.035 to +0.065 | $+961.95 | PASSES |
| Edge (model beats the ask by 3c+) | 2864 | 14.8% | 11.7% | +0.031 | +0.021 to +0.040 | $+877.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0819 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3399, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3398, bias $-4.53, sd $37.93 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3971 | 2010 | 55% | 57% |
| 60%-70% | 3549 | 2147 | 65% | 71% |
| 70%-80% | 2915 | 1944 | 75% | 82% |
| 80%-90% | 5773 | 2562 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3382 | 16039 | 0.1545 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3430 (3382 with decision logging, v16+)
- Markets with a signal: 1113
- Alerts attempted: 515 · delivered: 508 · delivery failed: 7
- Simulated fills (quote available, size not verified): 132
- Expired alerts: 376 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 441 markets, would have won 299, +385.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 467/508 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3503 · valid comparisons: 3231
- Missing/untrusted: 69 sampling gaps (>6s hole or <20 samples), 171 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.04, typical gap $8.40, worst $359.05
- Coinbase would have named the wrong winner: 89/3231 (2.8%)
- Rounds settling within $10 of the target: 336, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 843, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1482, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 507 (goal: 300)
- Simulated paper trades: 132 · no-trade (expired/unconfirmed): 375
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 55/132 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -176.12 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 515
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 232/507 | 275 | 0 | +231.60 |
| 10s | 217/507 | 290 | 0 | +180.69 |
| 20s | 182/507 | 325 | 0 | +3.68 |
| 30s | 132/507 | 375 | 0 | -176.12 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 319 · loops: 526276 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
