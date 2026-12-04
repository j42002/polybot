# polybot report

Updated 2026-12-04 19:55 UTC | 12604 checkpoints logged | 12149 graded | 2571 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2523 settled rounds observed · 386 alerts (380 delivered) · **114 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2440 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 163
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1589 on 2523 rounds -> model sharper
3. **Simulated profit after fees:** -144.21 on 114 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.38 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 114 trades at the live 0.11 coefficient -153.96 · zero fee -82.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 192/380 · 10s 182/380 · 20s 158/380 · 30s 114/380
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 237 runs, stalls over 5s 20/390986 loops, longest BTC price gap 21.8s · checks with no market quote 358/12332 (book fallback used 5015) · bad close samples 51 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 114/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 114/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 224/380 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 114 tickets at every delay (right 48/114): 5s -158.95 · 10s -161.04 · 20s -150.66 · 30s -144.21. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 78, of which right 53/78. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2316 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2304 | 66.8% | 65.7% | +0.011 | -0.008 to +0.029 | $+247.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 2307 | 67.7% | 67.9% | -0.002 | -0.021 to +0.017 | $-48.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1200 | 45.2% | 39.2% | +0.060 | +0.035 to +0.085 | $+721.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 501 | 61.9% | 51.1% | +0.108 | +0.066 to +0.150 | $+541.00 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2100 -> **model is sharper**

## 3:30 left (2454 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2433 | 65.5% | 64.4% | +0.011 | -0.006 to +0.028 | $+273.15 | NO EDGE |
| Lean (bet the side BTC is on now) | 2439 | 72.5% | 71.9% | +0.007 | -0.011 to +0.024 | $+159.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1432 | 37.5% | 33.3% | +0.042 | +0.020 to +0.064 | $+603.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 270 | 59.3% | 50.8% | +0.084 | +0.027 to +0.142 | $+227.13 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1882 -> **model is sharper**

## 3:00 left (2473 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2441 | 67.4% | 64.0% | +0.034 | +0.018 to +0.050 | $+832.55 | PASSES |
| Lean (bet the side BTC is on now) | 2444 | 75.9% | 75.4% | +0.005 | -0.011 to +0.021 | $+127.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1587 | 31.9% | 28.8% | +0.032 | +0.013 to +0.051 | $+507.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 112 | 86.6% | 71.9% | +0.148 | +0.083 to +0.212 | $+165.28 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1664 -> **model is sharper**

## 2:00 left (2472 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2289 | 60.9% | 59.5% | +0.014 | -0.001 to +0.028 | $+312.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 2244 | 81.6% | 80.5% | +0.011 | -0.004 to +0.026 | $+251.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1870 | 20.9% | 19.5% | +0.014 | -0.001 to +0.028 | $+254.43 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1289 -> **market is sharper**

## 1:00 left (2434 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1786 | 49.0% | 46.0% | +0.030 | +0.016 to +0.044 | $+538.07 | PASSES |
| Lean (bet the side BTC is on now) | 1465 | 85.7% | 81.4% | +0.042 | +0.025 to +0.060 | $+619.00 | PASSES |
| Edge (model beats the ask by 3c+) | 2166 | 14.4% | 11.5% | +0.028 | +0.017 to +0.039 | $+609.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0856 vs market 0.0905 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2566, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2565, bias $-4.71, sd $30.88 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2879 | 1474 | 55% | 57% |
| 60%-70% | 2669 | 1605 | 65% | 70% |
| 70%-80% | 2201 | 1465 | 75% | 81% |
| 80%-90% | 4389 | 1931 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2523 | 11969 | 0.1561 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2571 (2523 with decision logging, v16+)
- Markets with a signal: 856
- Alerts attempted: 386 · delivered: 380 · delivery failed: 6
- Simulated fills (quote available, size not verified): 114
- Expired alerts: 266 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 341 markets, would have won 225, +217.16 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 174 markets, would have won 135, +435.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 345/380 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2603 · valid comparisons: 2440
- Missing/untrusted: 51 sampling gaps (>6s hole or <20 samples), 104 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.66, typical gap $5.78, worst $109.38
- Coinbase would have named the wrong winner: 81/2440 (3.3%)
- Rounds settling within $10 of the target: 291, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 723, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1248, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 380 (goal: 300)
- Simulated paper trades: 114 · no-trade (expired/unconfirmed): 266
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/114 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -144.21 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 386
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 192/380 | 188 | 0 | +128.81 |
| 10s | 182/380 | 198 | 0 | +104.14 |
| 20s | 158/380 | 222 | 0 | +30.04 |
| 30s | 114/380 | 266 | 0 | -144.21 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 237 · loops: 390986 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
