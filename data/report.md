# polybot report

Updated 2026-12-12 08:07 UTC | 22359 checkpoints logged | 21203 graded | 4544 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4496 settled rounds observed · 667 alerts (657 delivered) · **171 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 103/4298 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 393
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1580 on 4496 rounds -> model sharper
3. **Simulated profit after fees:** -140.02 on 171 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.58 to +0.94
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 171 trades at the live 0.11 coefficient -154.73 · zero fee -47.03. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 295/657 · 10s 274/657 · 20s 234/657 · 30s 171/657
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 427 runs, stalls over 5s 40/704440 loops, longest BTC price gap 21.8s · checks with no market quote 1042/22087 (book fallback used 8215) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 171/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 171/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 402/656 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 171 tickets at every delay (right 74/171): 5s -179.91 · 10s -185.57 · 20s -176.91 · 30s -140.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 124, of which right 87/124. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4002 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3962 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+117.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 3965 | 67.8% | 67.7% | +0.001 | -0.013 to +0.015 | $+32.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2012 | 45.0% | 38.0% | +0.070 | +0.051 to +0.090 | $+1409.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 790 | 63.4% | 50.5% | +0.129 | +0.096 to +0.162 | $+1017.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2114 -> **model is sharper**

## 3:30 left (4251 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4199 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+842.46 | PASSES |
| Lean (bet the side BTC is on now) | 4205 | 72.7% | 71.8% | +0.009 | -0.004 to +0.022 | $+384.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2434 | 37.8% | 32.8% | +0.051 | +0.034 to +0.067 | $+1231.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 476 | 62.8% | 51.4% | +0.114 | +0.072 to +0.156 | $+542.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1880 -> **model is sharper**

## 3:00 left (4301 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4228 | 66.7% | 63.4% | +0.033 | +0.021 to +0.045 | $+1395.95 | PASSES |
| Lean (bet the side BTC is on now) | 4232 | 76.0% | 75.3% | +0.007 | -0.005 to +0.019 | $+289.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2717 | 32.2% | 28.1% | +0.041 | +0.026 to +0.056 | $+1113.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1678 -> **model is sharper**

## 2:00 left (4345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4024 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+933.70 | PASSES |
| Lean (bet the side BTC is on now) | 3953 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+953.92 | PASSES |
| Edge (model beats the ask by 3c+) | 3252 | 20.9% | 19.2% | +0.017 | +0.006 to +0.028 | $+557.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1262 -> **market is sharper**

## 1:00 left (4304 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3175 | 49.3% | 46.0% | +0.033 | +0.022 to +0.044 | $+1047.61 | PASSES |
| Lean (bet the side BTC is on now) | 2604 | 87.1% | 81.5% | +0.057 | +0.044 to +0.069 | $+1473.41 | PASSES |
| Edge (model beats the ask by 3c+) | 3796 | 14.5% | 11.7% | +0.029 | +0.021 to +0.037 | $+1083.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0798 vs market 0.0875 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4510, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4509, bias $-3.59, sd $34.88 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5183 | 2645 | 55% | 57% |
| 60%-70% | 4702 | 2843 | 65% | 71% |
| 70%-80% | 3800 | 2554 | 75% | 83% |
| 80%-90% | 7507 | 3400 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4496 | 21023 | 0.1539 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4544 (4496 with decision logging, v16+)
- Markets with a signal: 1396
- Alerts attempted: 667 · delivered: 657 · delivery failed: 10
- Simulated fills (quote available, size not verified): 171
- Expired alerts: 486 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 549 markets, would have won 374, +497.21 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 610/657 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4691 · valid comparisons: 4298
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 265 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.61, typical gap $7.86, worst $359.05
- Coinbase would have named the wrong winner: 103/4298 (2.4%)
- Rounds settling within $10 of the target: 448, wrong winner 97 (22%)
- Rounds settling within $25 of the target: 1113, wrong winner 103 (9%)
- Rounds settling within $50 of the target: 1993, wrong winner 103 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 656 (goal: 300)
- Simulated paper trades: 171 · no-trade (expired/unconfirmed): 485
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 74/171 = 43% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -140.02 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 667
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 295/656 | 361 | 0 | +339.97 |
| 10s | 274/656 | 382 | 0 | +290.88 |
| 20s | 234/656 | 422 | 0 | +89.93 |
| 30s | 171/656 | 485 | 0 | -140.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 427 · loops: 704440 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
