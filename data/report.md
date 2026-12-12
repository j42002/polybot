# polybot report

Updated 2026-12-12 10:57 UTC | 22517 checkpoints logged | 21351 graded | 4575 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4527 settled rounds observed · 670 alerts (660 delivered) · **173 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 103/4328 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 396
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1581 on 4527 rounds -> model sharper
3. **Simulated profit after fees:** -145.62 on 173 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.59 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 173 trades at the live 0.11 coefficient -160.48 · zero fee -51.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 298/660 · 10s 276/660 · 20s 236/660 · 30s 173/660
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 430 runs, stalls over 5s 40/709390 loops, longest BTC price gap 21.8s · checks with no market quote 1051/22245 (book fallback used 8273) · bad close samples 91 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 173/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 173/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 403/659 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 173 tickets at every delay (right 75/173): 5s -184.78 · 10s -190.91 · 20s -182.51 · 30s -145.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 125, of which right 87/125. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4030 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3990 | 65.9% | 65.6% | +0.003 | -0.011 to +0.017 | $+122.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 3993 | 67.8% | 67.8% | +0.000 | -0.014 to +0.015 | $+17.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2028 | 45.0% | 38.0% | +0.070 | +0.050 to +0.089 | $+1416.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 791 | 63.3% | 50.5% | +0.128 | +0.095 to +0.161 | $+1012.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2113 -> **model is sharper**

## 3:30 left (4281 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4229 | 66.4% | 64.4% | +0.020 | +0.007 to +0.033 | $+830.04 | PASSES |
| Lean (bet the side BTC is on now) | 4235 | 72.6% | 71.8% | +0.008 | -0.005 to +0.021 | $+349.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2449 | 37.8% | 32.8% | +0.050 | +0.033 to +0.067 | $+1222.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 479 | 62.6% | 51.4% | +0.112 | +0.070 to +0.154 | $+536.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1880 -> **model is sharper**

## 3:00 left (4331 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4256 | 66.7% | 63.4% | +0.032 | +0.020 to +0.045 | $+1380.08 | PASSES |
| Lean (bet the side BTC is on now) | 4262 | 75.9% | 75.3% | +0.006 | -0.006 to +0.018 | $+258.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2735 | 32.2% | 28.0% | +0.041 | +0.027 to +0.056 | $+1129.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 162 | 85.8% | 72.2% | +0.136 | +0.082 to +0.191 | $+220.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1679 -> **model is sharper**

## 2:00 left (4375 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4054 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+948.75 | PASSES |
| Lean (bet the side BTC is on now) | 3982 | 82.7% | 80.3% | +0.025 | +0.013 to +0.036 | $+978.15 | PASSES |
| Edge (model beats the ask by 3c+) | 3273 | 20.9% | 19.2% | +0.017 | +0.006 to +0.029 | $+571.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1264 -> **market is sharper**

## 1:00 left (4334 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3199 | 49.3% | 46.0% | +0.033 | +0.022 to +0.043 | $+1046.40 | PASSES |
| Lean (bet the side BTC is on now) | 2624 | 87.1% | 81.5% | +0.056 | +0.044 to +0.069 | $+1478.83 | PASSES |
| Edge (model beats the ask by 3c+) | 3821 | 14.5% | 11.7% | +0.028 | +0.020 to +0.036 | $+1079.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0800 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4541, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4540, bias $-3.57, sd $34.77 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5214 | 2660 | 55% | 57% |
| 60%-70% | 4740 | 2867 | 65% | 71% |
| 70%-80% | 3829 | 2572 | 75% | 83% |
| 80%-90% | 7557 | 3422 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4527 | 21171 | 0.1539 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4575 (4527 with decision logging, v16+)
- Markets with a signal: 1401
- Alerts attempted: 670 · delivered: 660 · delivery failed: 10
- Simulated fills (quote available, size not verified): 173
- Expired alerts: 487 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 552 markets, would have won 375, +489.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 250 markets, would have won 200, +689.22 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 613/660 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4724 · valid comparisons: 4328
- Missing/untrusted: 91 sampling gaps (>6s hole or <20 samples), 267 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.59, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 103/4328 (2.4%)
- Rounds settling within $10 of the target: 453, wrong winner 97 (21%)
- Rounds settling within $25 of the target: 1128, wrong winner 103 (9%)
- Rounds settling within $50 of the target: 2013, wrong winner 103 (5%)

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

- Runs: 430 · loops: 709390 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
