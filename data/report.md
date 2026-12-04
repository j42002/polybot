# polybot report

Updated 2026-12-04 05:43 UTC | 11870 checkpoints logged | 11447 graded | 2420 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2372 settled rounds observed · 361 alerts (355 delivered) · **108 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2295 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 143
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1594 on 2372 rounds -> model sharper
3. **Simulated profit after fees:** -147.02 on 108 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.82
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 108 trades at the live 0.11 coefficient -156.26 · zero fee -88.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 180/355 · 10s 170/355 · 20s 149/355 · 30s 108/355
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 222 runs, stalls over 5s 20/366236 loops, longest BTC price gap 21.8s · checks with no market quote 326/11598 (book fallback used 4720) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 108/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 108/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 211/355 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 108 tickets at every delay (right 45/108): 5s -172.34 · 10s -174.43 · 20s -159.85 · 30s -147.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 72, of which right 47/72. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2175 | 66.4% | 65.7% | +0.007 | -0.012 to +0.026 | $+156.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2178 | 67.5% | 68.0% | -0.005 | -0.024 to +0.015 | $-101.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1143 | 45.1% | 39.2% | +0.059 | +0.033 to +0.085 | $+674.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 479 | 62.4% | 51.2% | +0.112 | +0.069 to +0.155 | $+536.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2101 -> **model is sharper**

## 3:30 left (2312 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2291 | 65.7% | 64.6% | +0.011 | -0.006 to +0.029 | $+261.48 | NO EDGE |
| Lean (bet the side BTC is on now) | 2297 | 72.4% | 72.0% | +0.004 | -0.013 to +0.022 | $+101.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1350 | 37.4% | 33.3% | +0.041 | +0.018 to +0.064 | $+551.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 253 | 58.5% | 50.9% | +0.076 | +0.016 to +0.136 | $+191.89 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1881 -> **model is sharper**

## 3:00 left (2328 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2296 | 67.3% | 64.1% | +0.032 | +0.015 to +0.048 | $+727.91 | PASSES |
| Lean (bet the side BTC is on now) | 2299 | 75.7% | 75.5% | +0.002 | -0.014 to +0.019 | $+56.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1495 | 31.8% | 28.8% | +0.030 | +0.011 to +0.050 | $+455.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 106 | 85.8% | 72.1% | +0.137 | +0.069 to +0.205 | $+145.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1665 -> **model is sharper**

## 2:00 left (2328 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2154 | 60.8% | 59.3% | +0.015 | -0.001 to +0.030 | $+315.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 2110 | 81.2% | 80.4% | +0.008 | -0.008 to +0.024 | $+167.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1758 | 21.1% | 19.5% | +0.016 | +0.000 to +0.031 | $+273.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 87.5% | 72.6% | +0.149 | +0.066 to +0.232 | $+95.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1310 vs market 0.1305 -> **market is sharper**

## 1:00 left (2292 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1676 | 48.7% | 45.9% | +0.028 | +0.014 to +0.043 | $+476.12 | PASSES |
| Lean (bet the side BTC is on now) | 1379 | 85.4% | 81.3% | +0.041 | +0.023 to +0.059 | $+568.51 | PASSES |
| Edge (model beats the ask by 3c+) | 2040 | 14.2% | 11.5% | +0.027 | +0.015 to +0.038 | $+542.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0867 vs market 0.0910 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2415, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2414, bias $-4.78, sd $30.31 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2711 | 1377 | 55% | 57% |
| 60%-70% | 2495 | 1507 | 65% | 70% |
| 70%-80% | 2076 | 1378 | 75% | 81% |
| 80%-90% | 4154 | 1812 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2372 | 11267 | 0.1569 | 0.1594 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2420 (2372 with decision logging, v16+)
- Markets with a signal: 811
- Alerts attempted: 361 · delivered: 355 · delivery failed: 6
- Simulated fills (quote available, size not verified): 108
- Expired alerts: 247 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 325 markets, would have won 212, +182.47 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 168 markets, would have won 130, +415.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 322/355 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2438 · valid comparisons: 2295
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 87 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.57, typical gap $5.84, worst $109.38
- Coinbase would have named the wrong winner: 77/2295 (3.4%)
- Rounds settling within $10 of the target: 287, wrong winner 72 (25%)
- Rounds settling within $25 of the target: 705, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1210, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 355 (goal: 300)
- Simulated paper trades: 108 · no-trade (expired/unconfirmed): 247
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 45/108 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -147.02 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 361
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 180/355 | 175 | 0 | +52.23 |
| 10s | 170/355 | 185 | 0 | +27.56 |
| 20s | 149/355 | 206 | 0 | -17.00 |
| 30s | 108/355 | 247 | 0 | -147.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 222 · loops: 366236 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
