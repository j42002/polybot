# polybot report

Updated 2026-12-12 10:01 UTC | 22466 checkpoints logged | 21301 graded | 4565 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4517 settled rounds observed · 670 alerts (660 delivered) · **173 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 103/4319 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 394
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1581 on 4517 rounds -> model sharper
3. **Simulated profit after fees:** -145.62 on 173 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.59 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 173 trades at the live 0.11 coefficient -160.48 · zero fee -51.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 298/660 · 10s 276/660 · 20s 236/660 · 30s 173/660
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 429 runs, stalls over 5s 40/707740 loops, longest BTC price gap 21.8s · checks with no market quote 1051/22194 (book fallback used 8249) · bad close samples 91 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 173/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 173/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 403/659 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 173 tickets at every delay (right 75/173): 5s -184.78 · 10s -190.91 · 20s -182.51 · 30s -145.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 125, of which right 87/125. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4020 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3980 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+117.99 | NO EDGE |
| Lean (bet the side BTC is on now) | 3983 | 67.8% | 67.8% | +0.000 | -0.014 to +0.015 | $+13.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2022 | 45.0% | 38.0% | +0.070 | +0.050 to +0.089 | $+1405.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 791 | 63.3% | 50.5% | +0.128 | +0.095 to +0.161 | $+1012.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2114 -> **model is sharper**

## 3:30 left (4271 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4219 | 66.3% | 64.4% | +0.020 | +0.007 to +0.033 | $+825.05 | PASSES |
| Lean (bet the side BTC is on now) | 4225 | 72.6% | 71.8% | +0.008 | -0.005 to +0.021 | $+342.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2444 | 37.8% | 32.8% | +0.050 | +0.034 to +0.067 | $+1233.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 478 | 62.8% | 51.5% | +0.113 | +0.071 to +0.155 | $+540.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1882 -> **model is sharper**

## 3:00 left (4321 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4247 | 66.7% | 63.4% | +0.033 | +0.021 to +0.045 | $+1394.88 | PASSES |
| Lean (bet the side BTC is on now) | 4252 | 75.9% | 75.3% | +0.006 | -0.006 to +0.019 | $+265.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2729 | 32.2% | 28.0% | +0.041 | +0.027 to +0.056 | $+1128.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 160 | 86.2% | 72.3% | +0.140 | +0.086 to +0.194 | $+223.74 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1679 -> **model is sharper**

## 2:00 left (4365 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4044 | 61.8% | 59.5% | +0.024 | +0.013 to +0.035 | $+958.17 | PASSES |
| Lean (bet the side BTC is on now) | 3972 | 82.8% | 80.3% | +0.025 | +0.013 to +0.036 | $+978.54 | PASSES |
| Edge (model beats the ask by 3c+) | 3265 | 20.9% | 19.2% | +0.017 | +0.006 to +0.028 | $+565.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1262 -> **market is sharper**

## 1:00 left (4324 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3189 | 49.3% | 46.0% | +0.033 | +0.022 to +0.043 | $+1048.99 | PASSES |
| Lean (bet the side BTC is on now) | 2615 | 87.1% | 81.5% | +0.056 | +0.044 to +0.069 | $+1470.67 | PASSES |
| Edge (model beats the ask by 3c+) | 3813 | 14.5% | 11.7% | +0.029 | +0.020 to +0.037 | $+1086.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0799 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4531, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4530, bias $-3.58, sd $34.81 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5203 | 2654 | 55% | 57% |
| 60%-70% | 4729 | 2860 | 65% | 71% |
| 70%-80% | 3817 | 2565 | 75% | 83% |
| 80%-90% | 7541 | 3414 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4517 | 21121 | 0.154 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4565 (4517 with decision logging, v16+)
- Markets with a signal: 1399
- Alerts attempted: 670 · delivered: 660 · delivery failed: 10
- Simulated fills (quote available, size not verified): 173
- Expired alerts: 487 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 550 markets, would have won 375, +500.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 613/660 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4713 · valid comparisons: 4319
- Missing/untrusted: 91 sampling gaps (>6s hole or <20 samples), 265 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.60, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 103/4319 (2.4%)
- Rounds settling within $10 of the target: 452, wrong winner 97 (21%)
- Rounds settling within $25 of the target: 1123, wrong winner 103 (9%)
- Rounds settling within $50 of the target: 2006, wrong winner 103 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 659 (goal: 300)
- Simulated paper trades: 173 · no-trade (expired/unconfirmed): 486
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 75/173 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -145.62 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 670
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 298/659 | 361 | 0 | +324.68 |
| 10s | 276/659 | 383 | 0 | +285.54 |
| 20s | 236/659 | 423 | 0 | +84.33 |
| 30s | 173/659 | 486 | 0 | -145.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 429 · loops: 707740 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
