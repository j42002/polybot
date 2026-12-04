# polybot report

Updated 2026-12-04 02:52 UTC | 11713 checkpoints logged | 11309 graded | 2388 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2340 settled rounds observed · 358 alerts (352 delivered) · **108 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2265 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 140
2. **Model vs market accuracy (Brier, lower is better):** model 0.1570 vs market 0.1595 on 2340 rounds -> model sharper
3. **Simulated profit after fees:** -147.02 on 108 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.82
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 108 trades at the live 0.11 coefficient -156.26 · zero fee -88.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 179/352 · 10s 169/352 · 20s 149/352 · 30s 108/352
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 219 runs, stalls over 5s 20/361286 loops, longest BTC price gap 21.8s · checks with no market quote 307/11441 (book fallback used 4684) · bad close samples 47 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 108/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 108/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 209/352 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 108 tickets at every delay (right 45/108): 5s -172.34 · 10s -174.43 · 20s -159.85 · 30s -147.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 71, of which right 46/71. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2169 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2157 | 66.4% | 65.7% | +0.007 | -0.012 to +0.026 | $+147.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 2160 | 67.3% | 67.9% | -0.006 | -0.026 to +0.013 | $-135.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1133 | 45.5% | 39.4% | +0.061 | +0.035 to +0.087 | $+690.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 478 | 62.3% | 51.2% | +0.111 | +0.068 to +0.154 | $+531.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2107 -> **model is sharper**

## 3:30 left (2285 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2264 | 65.9% | 64.6% | +0.013 | -0.004 to +0.031 | $+301.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 2270 | 72.4% | 72.0% | +0.004 | -0.014 to +0.021 | $+83.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1333 | 37.3% | 33.3% | +0.040 | +0.017 to +0.063 | $+530.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 248 | 58.5% | 50.9% | +0.076 | +0.015 to +0.136 | $+187.76 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1853 vs market 0.1881 -> **model is sharper**

## 3:00 left (2297 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2265 | 67.3% | 64.1% | +0.032 | +0.016 to +0.049 | $+734.25 | PASSES |
| Lean (bet the side BTC is on now) | 2268 | 75.7% | 75.5% | +0.002 | -0.015 to +0.019 | $+39.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1475 | 31.9% | 28.8% | +0.031 | +0.011 to +0.051 | $+450.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 106 | 85.8% | 72.1% | +0.137 | +0.069 to +0.205 | $+145.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1664 -> **model is sharper**

## 2:00 left (2297 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2124 | 60.7% | 59.3% | +0.014 | -0.002 to +0.029 | $+293.22 | NO EDGE |
| Lean (bet the side BTC is on now) | 2081 | 81.2% | 80.5% | +0.006 | -0.010 to +0.022 | $+131.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1738 | 20.9% | 19.4% | +0.016 | -0.000 to +0.031 | $+269.51 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 61 | 86.9% | 72.3% | +0.146 | +0.059 to +0.233 | $+88.94 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1302 -> **market is sharper**

## 1:00 left (2261 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1652 | 48.7% | 45.8% | +0.029 | +0.014 to +0.044 | $+471.93 | PASSES |
| Lean (bet the side BTC is on now) | 1356 | 85.2% | 81.3% | +0.039 | +0.020 to +0.057 | $+522.84 | PASSES |
| Edge (model beats the ask by 3c+) | 2016 | 14.1% | 11.5% | +0.026 | +0.015 to +0.038 | $+530.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0870 vs market 0.0911 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2383, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2382, bias $-4.86, sd $30.16 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2670 | 1357 | 55% | 56% |
| 60%-70% | 2466 | 1487 | 65% | 70% |
| 70%-80% | 2055 | 1362 | 75% | 80% |
| 80%-90% | 4107 | 1788 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2340 | 11129 | 0.157 | 0.1595 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2388 (2340 with decision logging, v16+)
- Markets with a signal: 802
- Alerts attempted: 358 · delivered: 352 · delivery failed: 6
- Simulated fills (quote available, size not verified): 108
- Expired alerts: 244 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 320 markets, would have won 208, +175.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 167 markets, would have won 129, +410.96 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 319/352 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2405 · valid comparisons: 2265
- Missing/untrusted: 47 sampling gaps (>6s hole or <20 samples), 85 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.64, typical gap $5.84, worst $109.38
- Coinbase would have named the wrong winner: 77/2265 (3.4%)
- Rounds settling within $10 of the target: 283, wrong winner 72 (25%)
- Rounds settling within $25 of the target: 701, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1203, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 352 (goal: 300)
- Simulated paper trades: 108 · no-trade (expired/unconfirmed): 244
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 45/108 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -147.02 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 358
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 179/352 | 173 | 0 | +44.79 |
| 10s | 169/352 | 183 | 0 | +20.12 |
| 20s | 149/352 | 203 | 0 | -17.00 |
| 30s | 108/352 | 244 | 0 | -147.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 219 · loops: 361286 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
