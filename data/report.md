# polybot report

Updated 2026-12-04 06:39 UTC | 11924 checkpoints logged | 11496 graded | 2432 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2384 settled rounds observed · 362 alerts (356 delivered) · **108 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2307 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 142
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1595 on 2384 rounds -> model sharper
3. **Simulated profit after fees:** -147.02 on 108 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.82
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 108 trades at the live 0.11 coefficient -156.26 · zero fee -88.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 181/356 · 10s 171/356 · 20s 150/356 · 30s 108/356
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 223 runs, stalls over 5s 20/367886 loops, longest BTC price gap 21.8s · checks with no market quote 334/11652 (book fallback used 4735) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 108/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 108/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 212/356 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 108 tickets at every delay (right 45/108): 5s -172.34 · 10s -174.43 · 20s -159.85 · 30s -147.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 73, of which right 48/73. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2194 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2182 | 66.4% | 65.7% | +0.007 | -0.012 to +0.026 | $+149.77 | NO EDGE |
| Lean (bet the side BTC is on now) | 2185 | 67.5% | 68.0% | -0.005 | -0.024 to +0.014 | $-107.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1143 | 45.1% | 39.2% | +0.059 | +0.033 to +0.085 | $+674.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 479 | 62.4% | 51.2% | +0.112 | +0.069 to +0.155 | $+536.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2102 -> **model is sharper**

## 3:30 left (2322 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2301 | 65.7% | 64.5% | +0.011 | -0.006 to +0.029 | $+259.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 2307 | 72.3% | 72.0% | +0.004 | -0.014 to +0.021 | $+83.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1354 | 37.4% | 33.4% | +0.040 | +0.017 to +0.063 | $+544.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 254 | 58.7% | 50.9% | +0.078 | +0.018 to +0.138 | $+197.86 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1856 vs market 0.1886 -> **model is sharper**

## 3:00 left (2338 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2306 | 67.3% | 64.1% | +0.033 | +0.016 to +0.049 | $+753.98 | PASSES |
| Lean (bet the side BTC is on now) | 2309 | 75.7% | 75.5% | +0.002 | -0.015 to +0.019 | $+47.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1499 | 32.0% | 28.8% | +0.032 | +0.012 to +0.052 | $+473.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 106 | 85.8% | 72.1% | +0.137 | +0.069 to +0.205 | $+145.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1671 -> **model is sharper**

## 2:00 left (2339 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2165 | 60.9% | 59.4% | +0.016 | +0.000 to +0.031 | $+338.59 | PASSES |
| Lean (bet the side BTC is on now) | 2121 | 81.3% | 80.4% | +0.009 | -0.007 to +0.025 | $+191.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1767 | 21.1% | 19.5% | +0.016 | +0.000 to +0.031 | $+277.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 87.5% | 72.6% | +0.149 | +0.066 to +0.232 | $+95.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1304 -> **market is sharper**

## 1:00 left (2303 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1683 | 48.8% | 46.0% | +0.028 | +0.014 to +0.043 | $+477.10 | PASSES |
| Lean (bet the side BTC is on now) | 1385 | 85.5% | 81.3% | +0.042 | +0.024 to +0.060 | $+575.80 | PASSES |
| Edge (model beats the ask by 3c+) | 2050 | 14.1% | 11.5% | +0.027 | +0.015 to +0.038 | $+544.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0865 vs market 0.0908 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2427, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2426, bias $-4.82, sd $30.33 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2722 | 1384 | 55% | 57% |
| 60%-70% | 2508 | 1513 | 65% | 70% |
| 70%-80% | 2084 | 1386 | 75% | 81% |
| 80%-90% | 4171 | 1822 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2384 | 11316 | 0.1569 | 0.1595 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2432 (2384 with decision logging, v16+)
- Markets with a signal: 812
- Alerts attempted: 362 · delivered: 356 · delivery failed: 6
- Simulated fills (quote available, size not verified): 108
- Expired alerts: 248 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 325 markets, would have won 212, +182.47 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 168 markets, would have won 130, +415.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 323/356 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2449 · valid comparisons: 2307
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 86 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.57, typical gap $5.82, worst $109.38
- Coinbase would have named the wrong winner: 78/2307 (3.4%)
- Rounds settling within $10 of the target: 288, wrong winner 73 (25%)
- Rounds settling within $25 of the target: 708, wrong winner 78 (11%)
- Rounds settling within $50 of the target: 1214, wrong winner 78 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 356 (goal: 300)
- Simulated paper trades: 108 · no-trade (expired/unconfirmed): 248
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 45/108 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -147.02 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 362
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 181/356 | 175 | 0 | +67.96 |
| 10s | 171/356 | 185 | 0 | +43.29 |
| 20s | 150/356 | 206 | 0 | -1.27 |
| 30s | 108/356 | 248 | 0 | -147.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 223 · loops: 367886 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
