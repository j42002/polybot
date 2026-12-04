# polybot report

Updated 2026-12-04 11:24 UTC | 12183 checkpoints logged | 11743 graded | 2485 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2437 settled rounds observed · 372 alerts (366 delivered) · **110 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2358 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 146
2. **Model vs market accuracy (Brier, lower is better):** model 0.1560 vs market 0.1586 on 2437 rounds -> model sharper
3. **Simulated profit after fees:** -124.17 on 110 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.29 to +1.04
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 110 trades at the live 0.11 coefficient -133.57 · zero fee -64.75. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 186/366 · 10s 176/366 · 20s 153/366 · 30s 110/366
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 228 runs, stalls over 5s 20/376136 loops, longest BTC price gap 21.8s · checks with no market quote 345/11911 (book fallback used 4838) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 110/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 110/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 218/365 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 110 tickets at every delay (right 47/110): 5s -141.68 · 10s -143.77 · 20s -133.48 · 30s -124.17. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 75, of which right 50/75. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2238 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2226 | 66.6% | 65.8% | +0.008 | -0.011 to +0.027 | $+182.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 2229 | 67.6% | 68.0% | -0.004 | -0.023 to +0.015 | $-81.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1168 | 45.2% | 39.2% | +0.060 | +0.034 to +0.085 | $+699.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 487 | 62.4% | 51.2% | +0.112 | +0.070 to +0.155 | $+546.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2097 -> **model is sharper**

## 3:30 left (2372 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2351 | 65.8% | 64.4% | +0.013 | -0.004 to +0.031 | $+309.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 2357 | 72.6% | 72.0% | +0.007 | -0.011 to +0.024 | $+155.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1384 | 37.4% | 33.3% | +0.041 | +0.019 to +0.064 | $+572.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 259 | 59.5% | 50.8% | +0.086 | +0.027 to +0.145 | $+223.16 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (2390 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2358 | 67.3% | 64.1% | +0.032 | +0.016 to +0.048 | $+753.11 | PASSES |
| Lean (bet the side BTC is on now) | 2361 | 75.9% | 75.5% | +0.004 | -0.012 to +0.020 | $+95.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1533 | 31.6% | 28.7% | +0.029 | +0.009 to +0.048 | $+438.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 86.1% | 72.1% | +0.140 | +0.073 to +0.207 | $+151.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1658 -> **model is sharper**

## 2:00 left (2390 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2211 | 61.0% | 59.5% | +0.015 | +0.000 to +0.030 | $+336.05 | PASSES |
| Lean (bet the side BTC is on now) | 2167 | 81.6% | 80.5% | +0.011 | -0.005 to +0.026 | $+235.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1810 | 20.8% | 19.4% | +0.014 | -0.001 to +0.029 | $+251.95 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 65 | 87.7% | 72.6% | +0.151 | +0.070 to +0.233 | $+98.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1289 -> **market is sharper**

## 1:00 left (2353 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1721 | 48.9% | 46.0% | +0.030 | +0.015 to +0.044 | $+508.91 | PASSES |
| Lean (bet the side BTC is on now) | 1412 | 85.7% | 81.4% | +0.043 | +0.025 to +0.061 | $+609.89 | PASSES |
| Edge (model beats the ask by 3c+) | 2097 | 14.2% | 11.5% | +0.027 | +0.016 to +0.038 | $+568.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0853 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2480, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2479, bias $-4.68, sd $30.58 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2766 | 1413 | 55% | 57% |
| 60%-70% | 2570 | 1546 | 65% | 70% |
| 70%-80% | 2125 | 1412 | 75% | 81% |
| 80%-90% | 4271 | 1866 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2437 | 11563 | 0.156 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2485 (2437 with decision logging, v16+)
- Markets with a signal: 828
- Alerts attempted: 372 · delivered: 366 · delivery failed: 6
- Simulated fills (quote available, size not verified): 110
- Expired alerts: 256 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 331 markets, would have won 218, +205.86 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 169 markets, would have won 131, +422.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 332/366 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2504 · valid comparisons: 2358
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 90 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.59, typical gap $5.81, worst $109.38
- Coinbase would have named the wrong winner: 78/2358 (3.3%)
- Rounds settling within $10 of the target: 288, wrong winner 73 (25%)
- Rounds settling within $25 of the target: 711, wrong winner 78 (11%)
- Rounds settling within $50 of the target: 1220, wrong winner 78 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 365 (goal: 300)
- Simulated paper trades: 110 · no-trade (expired/unconfirmed): 255
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 47/110 = 43% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -124.17 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 372
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 185/365 | 180 | 0 | +114.82 |
| 10s | 175/365 | 190 | 0 | +90.15 |
| 20s | 153/365 | 212 | 0 | +37.30 |
| 30s | 110/365 | 255 | 0 | -124.17 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 228 · loops: 376136 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
