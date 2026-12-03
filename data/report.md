# polybot report

Updated 2026-12-03 12:35 UTC | 10928 checkpoints logged | 10558 graded | 2227 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2179 settled rounds observed · 341 alerts (335 delivered) · **105 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2113 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 127
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1585 on 2179 rounds -> model sharper
3. **Simulated profit after fees:** -160.66 on 105 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.73 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 105 trades at the live 0.11 coefficient -169.65 · zero fee -103.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 171/335 · 10s 161/335 · 20s 143/335 · 30s 105/335
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 204 runs, stalls over 5s 20/336536 loops, longest BTC price gap 21.8s · checks with no market quote 273/10656 (book fallback used 4390) · bad close samples 44 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 105/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 105/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 196/335 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 105 tickets at every delay (right 43/105): 5s -176.69 · 10s -178.78 · 20s -173.53 · 30s -160.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 66, of which right 41/66. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2035 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2023 | 67.1% | 65.8% | +0.013 | -0.007 to +0.033 | $+259.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 2026 | 67.5% | 68.0% | -0.005 | -0.025 to +0.014 | $-110.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1070 | 45.4% | 39.6% | +0.058 | +0.031 to +0.085 | $+621.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 459 | 62.3% | 51.3% | +0.110 | +0.066 to +0.154 | $+503.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (2133 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2112 | 66.0% | 64.5% | +0.014 | -0.004 to +0.032 | $+298.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 2118 | 72.4% | 72.1% | +0.003 | -0.015 to +0.022 | $+66.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1251 | 36.6% | 33.3% | +0.033 | +0.009 to +0.056 | $+410.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 233 | 56.2% | 50.6% | +0.056 | -0.007 to +0.119 | $+129.99 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1847 vs market 0.1865 -> **model is sharper**

## 3:00 left (2141 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2109 | 67.0% | 64.0% | +0.030 | +0.013 to +0.048 | $+638.18 | PASSES |
| Lean (bet the side BTC is on now) | 2112 | 75.8% | 75.6% | +0.002 | -0.015 to +0.019 | $+40.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1386 | 32.1% | 29.1% | +0.030 | +0.010 to +0.051 | $+421.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1657 -> **model is sharper**

## 2:00 left (2141 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1981 | 60.3% | 59.0% | +0.013 | -0.003 to +0.029 | $+262.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 1938 | 81.4% | 80.5% | +0.008 | -0.008 to +0.025 | $+159.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1618 | 20.9% | 19.4% | +0.015 | -0.001 to +0.031 | $+236.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 58 | 86.2% | 72.6% | +0.136 | +0.046 to +0.227 | $+79.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1288 -> **market is sharper**

## 1:00 left (2108 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1543 | 48.6% | 46.0% | +0.026 | +0.011 to +0.042 | $+404.58 | PASSES |
| Lean (bet the side BTC is on now) | 1267 | 84.8% | 81.5% | +0.034 | +0.015 to +0.053 | $+427.63 | PASSES |
| Edge (model beats the ask by 3c+) | 1879 | 13.9% | 11.4% | +0.026 | +0.014 to +0.037 | $+483.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0882 vs market 0.0913 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2222, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2221, bias $-5.79, sd $24.81 (set BASIS_SD near 25)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2474 | 1253 | 55% | 56% |
| 60%-70% | 2289 | 1376 | 65% | 70% |
| 70%-80% | 1919 | 1266 | 75% | 80% |
| 80%-90% | 3865 | 1666 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2179 | 10378 | 0.1565 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2227 (2179 with decision logging, v16+)
- Markets with a signal: 765
- Alerts attempted: 341 · delivered: 335 · delivery failed: 6
- Simulated fills (quote available, size not verified): 105
- Expired alerts: 230 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 306 markets, would have won 197, +147.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 160 markets, would have won 123, +384.56 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 302/335 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2240 · valid comparisons: 2113
- Missing/untrusted: 44 sampling gaps (>6s hole or <20 samples), 75 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.74, typical gap $5.83, worst $109.38
- Coinbase would have named the wrong winner: 77/2113 (3.6%)
- Rounds settling within $10 of the target: 277, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 689, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1177, wrong winner 77 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 335 (goal: 300)
- Simulated paper trades: 105 · no-trade (expired/unconfirmed): 230
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/105 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -160.66 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 341
- Coinbase trade -> we received it: median 1001 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 171/335 | 164 | 0 | -21.01 |
| 10s | 161/335 | 174 | 0 | -45.68 |
| 20s | 143/335 | 192 | 0 | -68.10 |
| 30s | 105/335 | 230 | 0 | -160.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 204 · loops: 336536 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
