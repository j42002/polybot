# polybot report

Updated 2026-12-07 17:08 UTC | 16364 checkpoints logged | 15773 graded | 3333 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3285 settled rounds observed · 500 alerts (493 delivered) · **128 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3139 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 265
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1583 on 3285 rounds -> model sharper
3. **Simulated profit after fees:** -156.14 on 128 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.22 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 128 trades at the live 0.11 coefficient -167.07 · zero fee -87.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 224/493 · 10s 211/493 · 20s 177/493 · 30s 128/493
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 310 runs, stalls over 5s 24/511426 loops, longest BTC price gap 21.8s · checks with no market quote 480/16092 (book fallback used 6157) · bad close samples 67 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 128/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 128/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 297/492 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 128 tickets at every delay (right 54/128): 5s -175.30 · 10s -180.50 · 20s -165.20 · 30s -156.14. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 96, of which right 67/96. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3021 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2984 | 66.8% | 65.4% | +0.014 | -0.002 to +0.030 | $+416.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 2987 | 67.9% | 67.7% | +0.002 | -0.014 to +0.019 | $+67.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1549 | 45.4% | 38.6% | +0.068 | +0.046 to +0.090 | $+1055.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 633 | 63.3% | 50.6% | +0.127 | +0.090 to +0.164 | $+804.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2106 -> **model is sharper**

## 3:30 left (3184 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3136 | 66.2% | 64.4% | +0.017 | +0.002 to +0.032 | $+542.26 | PASSES |
| Lean (bet the side BTC is on now) | 3142 | 72.6% | 71.8% | +0.008 | -0.007 to +0.023 | $+261.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1842 | 37.7% | 33.1% | +0.045 | +0.026 to +0.065 | $+834.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 353 | 62.3% | 51.4% | +0.109 | +0.060 to +0.158 | $+386.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1831 vs market 0.1870 -> **model is sharper**

## 3:00 left (3208 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3144 | 67.3% | 64.1% | +0.032 | +0.018 to +0.046 | $+1011.06 | PASSES |
| Lean (bet the side BTC is on now) | 3148 | 75.8% | 75.4% | +0.004 | -0.010 to +0.018 | $+119.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2041 | 31.7% | 28.2% | +0.035 | +0.018 to +0.052 | $+705.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 130 | 86.9% | 72.1% | +0.148 | +0.089 to +0.207 | $+192.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1665 -> **model is sharper**

## 2:00 left (3203 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2952 | 60.8% | 59.3% | +0.015 | +0.002 to +0.028 | $+436.80 | PASSES |
| Lean (bet the side BTC is on now) | 2891 | 82.1% | 80.3% | +0.018 | +0.004 to +0.031 | $+506.45 | PASSES |
| Edge (model beats the ask by 3c+) | 2416 | 20.7% | 19.3% | +0.014 | +0.001 to +0.027 | $+338.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 82 | 89.0% | 72.7% | +0.164 | +0.095 to +0.232 | $+134.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1275 -> **market is sharper**

## 1:00 left (3157 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2311 | 49.0% | 45.9% | +0.031 | +0.019 to +0.044 | $+726.28 | PASSES |
| Lean (bet the side BTC is on now) | 1889 | 86.4% | 81.5% | +0.049 | +0.034 to +0.064 | $+925.66 | PASSES |
| Edge (model beats the ask by 3c+) | 2784 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+833.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0822 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3302, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3301, bias $-4.59, sd $38.26 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3846 | 1949 | 55% | 57% |
| 60%-70% | 3452 | 2089 | 65% | 71% |
| 70%-80% | 2847 | 1892 | 75% | 82% |
| 80%-90% | 5617 | 2490 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3285 | 15593 | 0.1546 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3333 (3285 with decision logging, v16+)
- Markets with a signal: 1086
- Alerts attempted: 500 · delivered: 493 · delivery failed: 7
- Simulated fills (quote available, size not verified): 128
- Expired alerts: 365 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 428 markets, would have won 290, +371.14 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 214 markets, would have won 170, +578.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 453/493 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3404 · valid comparisons: 3139
- Missing/untrusted: 67 sampling gaps (>6s hole or <20 samples), 166 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.15, typical gap $8.48, worst $359.05
- Coinbase would have named the wrong winner: 88/3139 (2.8%)
- Rounds settling within $10 of the target: 328, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 823, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1447, wrong winner 88 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 492 (goal: 300)
- Simulated paper trades: 128 · no-trade (expired/unconfirmed): 364
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/128 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -156.14 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 500
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 224/492 | 268 | 0 | +237.21 |
| 10s | 211/492 | 281 | 0 | +200.42 |
| 20s | 177/492 | 315 | 0 | +12.89 |
| 30s | 128/492 | 364 | 0 | -156.14 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 310 · loops: 511426 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
