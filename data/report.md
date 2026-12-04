# polybot report

Updated 2026-12-04 16:08 UTC | 12393 checkpoints logged | 11946 graded | 2529 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2481 settled rounds observed · 382 alerts (376 delivered) · **113 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 79/2399 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 160
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1587 on 2481 rounds -> model sharper
3. **Simulated profit after fees:** -155.91 on 113 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +0.75
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 113 trades at the live 0.11 coefficient -165.58 · zero fee -94.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 190/376 · 10s 180/376 · 20s 156/376 · 30s 113/376
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 233 runs, stalls over 5s 20/384386 loops, longest BTC price gap 21.8s · checks with no market quote 355/12121 (book fallback used 4932) · bad close samples 50 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 113/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 113/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 222/376 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 113 tickets at every delay (right 47/113): 5s -173.38 · 10s -175.47 · 20s -165.09 · 30s -155.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 77, of which right 52/77. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2265 | 66.7% | 65.7% | +0.010 | -0.009 to +0.028 | $+216.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 2268 | 67.8% | 67.9% | -0.002 | -0.020 to +0.017 | $-35.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1191 | 45.1% | 39.2% | +0.059 | +0.034 to +0.085 | $+706.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 499 | 61.9% | 51.1% | +0.108 | +0.066 to +0.150 | $+539.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2099 -> **model is sharper**

## 3:30 left (2413 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2392 | 65.6% | 64.4% | +0.012 | -0.005 to +0.029 | $+290.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 2398 | 72.6% | 71.9% | +0.007 | -0.010 to +0.025 | $+177.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1407 | 37.4% | 33.3% | +0.041 | +0.018 to +0.063 | $+569.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 264 | 59.1% | 50.9% | +0.082 | +0.024 to +0.141 | $+217.40 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1847 vs market 0.1880 -> **model is sharper**

## 3:00 left (2431 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2399 | 67.3% | 64.0% | +0.033 | +0.017 to +0.049 | $+791.62 | PASSES |
| Lean (bet the side BTC is on now) | 2402 | 75.9% | 75.5% | +0.005 | -0.012 to +0.021 | $+109.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1561 | 31.7% | 28.7% | +0.030 | +0.011 to +0.050 | $+471.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1662 -> **model is sharper**

## 2:00 left (2431 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2251 | 60.8% | 59.5% | +0.013 | -0.002 to +0.028 | $+301.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 2206 | 81.6% | 80.5% | +0.011 | -0.004 to +0.027 | $+251.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1842 | 20.8% | 19.5% | +0.013 | -0.002 to +0.028 | $+243.47 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1288 -> **market is sharper**

## 1:00 left (2394 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1753 | 48.9% | 46.0% | +0.029 | +0.015 to +0.043 | $+509.17 | PASSES |
| Lean (bet the side BTC is on now) | 1437 | 85.7% | 81.3% | +0.044 | +0.027 to +0.062 | $+634.53 | PASSES |
| Edge (model beats the ask by 3c+) | 2134 | 14.3% | 11.6% | +0.028 | +0.017 to +0.038 | $+589.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0854 vs market 0.0903 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2524, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2523, bias $-4.75, sd $30.66 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2828 | 1446 | 55% | 57% |
| 60%-70% | 2612 | 1572 | 65% | 70% |
| 70%-80% | 2166 | 1439 | 75% | 81% |
| 80%-90% | 4329 | 1897 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2481 | 11766 | 0.1561 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2529 (2481 with decision logging, v16+)
- Markets with a signal: 845
- Alerts attempted: 382 · delivered: 376 · delivery failed: 6
- Simulated fills (quote available, size not verified): 113
- Expired alerts: 263 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 337 markets, would have won 221, +202.02 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 170 markets, would have won 132, +427.87 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 342/376 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2559 · valid comparisons: 2399
- Missing/untrusted: 50 sampling gaps (>6s hole or <20 samples), 102 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.61, typical gap $5.80, worst $109.38
- Coinbase would have named the wrong winner: 79/2399 (3.3%)
- Rounds settling within $10 of the target: 290, wrong winner 74 (26%)
- Rounds settling within $25 of the target: 715, wrong winner 79 (11%)
- Rounds settling within $50 of the target: 1235, wrong winner 79 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 376 (goal: 300)
- Simulated paper trades: 113 · no-trade (expired/unconfirmed): 263
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 47/113 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -155.91 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 382
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 190/376 | 186 | 0 | +104.46 |
| 10s | 180/376 | 196 | 0 | +79.79 |
| 20s | 156/376 | 220 | 0 | +5.69 |
| 30s | 113/376 | 263 | 0 | -155.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 233 · loops: 384386 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
