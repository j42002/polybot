# polybot report

Updated 2026-12-08 14:00 UTC | 17513 checkpoints logged | 16869 graded | 3568 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3520 settled rounds observed · 529 alerts (522 delivered) · **139 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3363 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 283
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 3520 rounds -> model sharper
3. **Simulated profit after fees:** -163.20 on 139 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.13 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 139 trades at the live 0.11 coefficient -175.14 · zero fee -87.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 240/522 · 10s 225/522 · 20s 190/522 · 30s 139/522
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 332 runs, stalls over 5s 25/547725 loops, longest BTC price gap 21.8s · checks with no market quote 531/17241 (book fallback used 6602) · bad close samples 71 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 139/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 139/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 315/521 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 139 tickets at every delay (right 58/139): 5s -197.49 · 10s -202.55 · 20s -187.25 · 30s -163.20. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3220 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3183 | 66.6% | 65.5% | +0.011 | -0.005 to +0.027 | $+345.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 3186 | 67.9% | 67.7% | +0.002 | -0.013 to +0.018 | $+79.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1627 | 45.3% | 38.3% | +0.070 | +0.048 to +0.091 | $+1131.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 658 | 62.9% | 50.5% | +0.124 | +0.088 to +0.161 | $+816.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2110 -> **model is sharper**

## 3:30 left (3411 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3363 | 66.5% | 64.5% | +0.020 | +0.005 to +0.034 | $+668.53 | PASSES |
| Lean (bet the side BTC is on now) | 3369 | 72.9% | 71.8% | +0.011 | -0.004 to +0.026 | $+371.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1968 | 37.8% | 33.0% | +0.048 | +0.029 to +0.066 | $+942.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 377 | 62.9% | 51.4% | +0.115 | +0.068 to +0.162 | $+432.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1869 -> **model is sharper**

## 3:00 left (3433 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3369 | 67.4% | 64.2% | +0.032 | +0.018 to +0.046 | $+1081.56 | PASSES |
| Lean (bet the side BTC is on now) | 3373 | 75.7% | 75.5% | +0.002 | -0.011 to +0.016 | $+82.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2189 | 31.7% | 28.0% | +0.037 | +0.021 to +0.053 | $+811.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 137 | 87.6% | 72.2% | +0.154 | +0.098 to +0.210 | $+211.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1666 -> **model is sharper**

## 2:00 left (3427 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3157 | 60.8% | 59.1% | +0.017 | +0.004 to +0.029 | $+527.03 | PASSES |
| Lean (bet the side BTC is on now) | 3094 | 82.2% | 80.2% | +0.019 | +0.006 to +0.032 | $+591.93 | PASSES |
| Edge (model beats the ask by 3c+) | 2583 | 20.7% | 19.2% | +0.015 | +0.002 to +0.027 | $+380.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 85 | 89.4% | 72.7% | +0.167 | +0.100 to +0.233 | $+141.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1272 -> **market is sharper**

## 1:00 left (3378 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2479 | 49.3% | 46.0% | +0.033 | +0.021 to +0.045 | $+814.34 | PASSES |
| Lean (bet the side BTC is on now) | 2025 | 86.4% | 81.3% | +0.051 | +0.036 to +0.065 | $+1023.72 | PASSES |
| Edge (model beats the ask by 3c+) | 2975 | 14.8% | 11.8% | +0.030 | +0.021 to +0.039 | $+897.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3537, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3536, bias $-4.47, sd $37.34 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4158 | 2095 | 55% | 57% |
| 60%-70% | 3686 | 2229 | 65% | 70% |
| 70%-80% | 3013 | 2013 | 75% | 82% |
| 80%-90% | 6001 | 2658 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3520 | 16689 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3568 (3520 with decision logging, v16+)
- Markets with a signal: 1139
- Alerts attempted: 529 · delivered: 522 · delivery failed: 7
- Simulated fills (quote available, size not verified): 139
- Expired alerts: 383 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 454 markets, would have won 308, +408.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 217 markets, would have won 173, +589.27 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 481/522 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3646 · valid comparisons: 3363
- Missing/untrusted: 71 sampling gaps (>6s hole or <20 samples), 180 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.86, typical gap $8.30, worst $359.05
- Coinbase would have named the wrong winner: 90/3363 (2.7%)
- Rounds settling within $10 of the target: 349, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 875, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1547, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 521 (goal: 300)
- Simulated paper trades: 139 · no-trade (expired/unconfirmed): 382
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 58/139 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -163.20 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 529
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 240/521 | 281 | 0 | +240.69 |
| 10s | 225/521 | 296 | 0 | +189.85 |
| 20s | 190/521 | 331 | 0 | +12.84 |
| 30s | 139/521 | 382 | 0 | -163.20 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 332 · loops: 547725 · loops over 5s: 25 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
