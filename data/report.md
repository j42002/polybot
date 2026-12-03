# polybot report

Updated 2026-12-03 23:58 UTC | 11555 checkpoints logged | 11159 graded | 2356 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2308 settled rounds observed · 354 alerts (348 delivered) · **107 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2236 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 136
2. **Model vs market accuracy (Brier, lower is better):** model 0.1571 vs market 0.1596 on 2308 rounds -> model sharper
3. **Simulated profit after fees:** -151.63 on 107 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.61 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 107 trades at the live 0.11 coefficient -160.82 · zero fee -93.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 177/348 · 10s 167/348 · 20s 148/348 · 30s 107/348
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 216 runs, stalls over 5s 20/356336 loops, longest BTC price gap 21.8s · checks with no market quote 301/11283 (book fallback used 4645) · bad close samples 45 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 107/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 107/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 205/348 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 107 tickets at every delay (right 44/107): 5s -176.95 · 10s -179.04 · 20s -164.46 · 30s -151.63. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 70, of which right 45/70. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2130 | 66.4% | 65.7% | +0.007 | -0.013 to +0.026 | $+147.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 2133 | 67.2% | 67.9% | -0.007 | -0.027 to +0.012 | $-159.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1123 | 45.4% | 39.4% | +0.060 | +0.034 to +0.086 | $+677.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 475 | 62.1% | 51.2% | +0.109 | +0.066 to +0.152 | $+517.17 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2051 vs market 0.2109 -> **model is sharper**

## 3:30 left (2255 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2234 | 66.0% | 64.5% | +0.014 | -0.004 to +0.032 | $+319.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 2240 | 72.3% | 72.0% | +0.003 | -0.015 to +0.021 | $+74.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1320 | 37.2% | 33.4% | +0.038 | +0.015 to +0.061 | $+504.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 246 | 58.1% | 50.9% | +0.072 | +0.011 to +0.133 | $+177.03 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1854 vs market 0.1880 -> **model is sharper**

## 3:00 left (2266 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2234 | 67.2% | 64.0% | +0.032 | +0.015 to +0.049 | $+712.23 | PASSES |
| Lean (bet the side BTC is on now) | 2237 | 75.6% | 75.5% | +0.001 | -0.016 to +0.018 | $+28.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1458 | 32.0% | 28.8% | +0.031 | +0.011 to +0.052 | $+457.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1668 -> **model is sharper**

## 2:00 left (2266 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2098 | 60.8% | 59.3% | +0.015 | -0.001 to +0.030 | $+305.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 2055 | 81.2% | 80.5% | +0.007 | -0.009 to +0.023 | $+136.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1712 | 21.1% | 19.5% | +0.016 | +0.001 to +0.032 | $+278.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 61 | 86.9% | 72.3% | +0.146 | +0.059 to +0.233 | $+88.94 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1305 -> **market is sharper**

## 1:00 left (2230 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1633 | 48.7% | 45.9% | +0.029 | +0.014 to +0.044 | $+471.66 | PASSES |
| Lean (bet the side BTC is on now) | 1340 | 85.2% | 81.4% | +0.038 | +0.020 to +0.056 | $+509.10 | PASSES |
| Edge (model beats the ask by 3c+) | 1987 | 14.0% | 11.4% | +0.027 | +0.015 to +0.038 | $+528.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0871 vs market 0.0911 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2351, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2350, bias $-4.60, sd $29.88 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2642 | 1339 | 55% | 56% |
| 60%-70% | 2430 | 1467 | 65% | 69% |
| 70%-80% | 2026 | 1341 | 75% | 80% |
| 80%-90% | 4050 | 1764 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2308 | 10979 | 0.1571 | 0.1596 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2356 (2308 with decision logging, v16+)
- Markets with a signal: 797
- Alerts attempted: 354 · delivered: 348 · delivery failed: 6
- Simulated fills (quote available, size not verified): 107
- Expired alerts: 241 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 319 markets, would have won 207, +173.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 166 markets, would have won 128, +404.98 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 315/348 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2372 · valid comparisons: 2236
- Missing/untrusted: 45 sampling gaps (>6s hole or <20 samples), 83 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.69, typical gap $5.85, worst $109.38
- Coinbase would have named the wrong winner: 77/2236 (3.4%)
- Rounds settling within $10 of the target: 281, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 698, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1198, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 348 (goal: 300)
- Simulated paper trades: 107 · no-trade (expired/unconfirmed): 241
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/107 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -151.63 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 354
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1573 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 177/348 | 171 | 0 | +26.92 |
| 10s | 167/348 | 181 | 0 | +2.25 |
| 20s | 148/348 | 200 | 0 | -21.61 |
| 30s | 107/348 | 241 | 0 | -151.63 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 216 · loops: 356336 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
