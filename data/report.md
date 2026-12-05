# polybot report

Updated 2026-12-05 02:33 UTC | 12969 checkpoints logged | 12504 graded | 2646 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2598 settled rounds observed · 400 alerts (394 delivered) · **116 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2511 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 169
2. **Model vs market accuracy (Brier, lower is better):** model 0.1559 vs market 0.1589 on 2598 rounds -> model sharper
3. **Simulated profit after fees:** -165.34 on 116 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.52 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 116 trades at the live 0.11 coefficient -175.27 · zero fee -102.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 196/394 · 10s 186/394 · 20s 160/394 · 30s 116/394
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 244 runs, stalls over 5s 20/402536 loops, longest BTC price gap 21.8s · checks with no market quote 370/12697 (book fallback used 5131) · bad close samples 52 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 116/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 116/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 233/394 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 116 tickets at every delay (right 48/116): 5s -180.07 · 10s -182.16 · 20s -171.78 · 30s -165.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 80, of which right 55/80. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2383 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2371 | 66.8% | 65.5% | +0.013 | -0.005 to +0.032 | $+311.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 2374 | 67.9% | 67.8% | +0.000 | -0.018 to +0.019 | $+11.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1234 | 45.6% | 39.2% | +0.065 | +0.040 to +0.089 | $+796.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 516 | 62.4% | 51.0% | +0.114 | +0.072 to +0.155 | $+586.42 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2107 -> **model is sharper**

## 3:30 left (2526 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2505 | 65.6% | 64.4% | +0.012 | -0.005 to +0.029 | $+308.50 | NO EDGE |
| Lean (bet the side BTC is on now) | 2511 | 72.5% | 71.8% | +0.007 | -0.010 to +0.024 | $+181.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1474 | 37.4% | 33.3% | +0.041 | +0.019 to +0.063 | $+607.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 281 | 58.7% | 50.7% | +0.080 | +0.024 to +0.136 | $+225.12 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1849 vs market 0.1883 -> **model is sharper**

## 3:00 left (2545 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2513 | 67.3% | 64.0% | +0.032 | +0.016 to +0.048 | $+806.33 | PASSES |
| Lean (bet the side BTC is on now) | 2516 | 75.9% | 75.4% | +0.005 | -0.011 to +0.021 | $+130.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1632 | 32.0% | 28.8% | +0.032 | +0.013 to +0.051 | $+525.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 115 | 86.1% | 71.9% | +0.142 | +0.077 to +0.207 | $+163.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1669 -> **model is sharper**

## 2:00 left (2544 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2359 | 60.9% | 59.5% | +0.013 | -0.001 to +0.028 | $+318.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 2314 | 81.5% | 80.4% | +0.011 | -0.004 to +0.026 | $+261.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1925 | 20.8% | 19.6% | +0.012 | -0.002 to +0.027 | $+235.64 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 68 | 88.2% | 72.6% | +0.157 | +0.079 to +0.235 | $+106.64 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1285 -> **market is sharper**

## 1:00 left (2506 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1841 | 49.0% | 46.0% | +0.030 | +0.016 to +0.044 | $+553.39 | PASSES |
| Lean (bet the side BTC is on now) | 1510 | 86.0% | 81.5% | +0.045 | +0.028 to +0.062 | $+676.17 | PASSES |
| Edge (model beats the ask by 3c+) | 2234 | 14.5% | 11.7% | +0.028 | +0.017 to +0.039 | $+626.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0845 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2641, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2640, bias $-4.53, sd $37.04 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2984 | 1523 | 55% | 57% |
| 60%-70% | 2736 | 1652 | 65% | 70% |
| 70%-80% | 2280 | 1512 | 75% | 81% |
| 80%-90% | 4493 | 1984 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2598 | 12324 | 0.1559 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2646 (2598 with decision logging, v16+)
- Markets with a signal: 884
- Alerts attempted: 400 · delivered: 394 · delivery failed: 6
- Simulated fills (quote available, size not verified): 116
- Expired alerts: 278 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 350 markets, would have won 229, +209.47 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 180 markets, would have won 141, +467.07 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 358/394 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2680 · valid comparisons: 2511
- Missing/untrusted: 52 sampling gaps (>6s hole or <20 samples), 109 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.82, typical gap $9.14, worst $359.05
- Coinbase would have named the wrong winner: 81/2511 (3.2%)
- Rounds settling within $10 of the target: 292, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 725, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1256, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 394 (goal: 300)
- Simulated paper trades: 116 · no-trade (expired/unconfirmed): 278
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/116 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -165.34 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 400
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 196/394 | 198 | 0 | +128.14 |
| 10s | 186/394 | 208 | 0 | +103.47 |
| 20s | 160/394 | 234 | 0 | +8.92 |
| 30s | 116/394 | 278 | 0 | -165.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 244 · loops: 402536 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
