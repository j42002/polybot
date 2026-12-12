# polybot report

Updated 2026-12-12 06:13 UTC | 22255 checkpoints logged | 21113 graded | 4523 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4475 settled rounds observed · 663 alerts (653 delivered) · **168 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 101/4278 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 391
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1583 on 4475 rounds -> model sharper
3. **Simulated profit after fees:** -152.86 on 168 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.69 to +0.87
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 168 trades at the live 0.11 coefficient -167.31 · zero fee -61.54. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 291/653 · 10s 270/653 · 20s 231/653 · 30s 168/653
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 425 runs, stalls over 5s 40/701140 loops, longest BTC price gap 21.8s · checks with no market quote 1031/21983 (book fallback used 8172) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 168/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 168/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 399/652 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 168 tickets at every delay (right 72/168): 5s -195.77 · 10s -201.43 · 20s -192.10 · 30s -152.86. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3984 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3944 | 65.8% | 65.5% | +0.003 | -0.012 to +0.017 | $+108.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 3947 | 67.8% | 67.7% | +0.001 | -0.013 to +0.016 | $+47.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2002 | 45.1% | 38.0% | +0.071 | +0.051 to +0.090 | $+1412.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 786 | 63.5% | 50.6% | +0.129 | +0.096 to +0.162 | $+1014.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2117 -> **model is sharper**

## 3:30 left (4233 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4181 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+832.26 | PASSES |
| Lean (bet the side BTC is on now) | 4187 | 72.7% | 71.8% | +0.009 | -0.004 to +0.022 | $+372.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2426 | 37.8% | 32.8% | +0.051 | +0.034 to +0.067 | $+1230.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 474 | 62.9% | 51.4% | +0.114 | +0.072 to +0.157 | $+542.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1882 -> **model is sharper**

## 3:00 left (4284 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4211 | 66.8% | 63.4% | +0.033 | +0.021 to +0.045 | $+1394.95 | PASSES |
| Lean (bet the side BTC is on now) | 4215 | 75.9% | 75.3% | +0.006 | -0.006 to +0.018 | $+258.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2709 | 32.2% | 28.1% | +0.041 | +0.027 to +0.056 | $+1122.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1681 -> **model is sharper**

## 2:00 left (4327 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4006 | 61.8% | 59.5% | +0.023 | +0.012 to +0.035 | $+941.22 | PASSES |
| Lean (bet the side BTC is on now) | 3935 | 82.6% | 80.3% | +0.024 | +0.012 to +0.035 | $+933.70 | PASSES |
| Edge (model beats the ask by 3c+) | 3242 | 21.0% | 19.2% | +0.017 | +0.006 to +0.029 | $+560.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1266 vs market 0.1265 -> **market is sharper**

## 1:00 left (4285 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3160 | 49.4% | 46.0% | +0.033 | +0.023 to +0.044 | $+1054.74 | PASSES |
| Lean (bet the side BTC is on now) | 2592 | 87.1% | 81.5% | +0.056 | +0.043 to +0.069 | $+1455.56 | PASSES |
| Edge (model beats the ask by 3c+) | 3781 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1095.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0799 vs market 0.0878 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4489, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4488, bias $-3.62, sd $34.95 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5162 | 2632 | 55% | 57% |
| 60%-70% | 4681 | 2832 | 65% | 70% |
| 70%-80% | 3781 | 2542 | 75% | 83% |
| 80%-90% | 7478 | 3386 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4475 | 20933 | 0.154 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4523 (4475 with decision logging, v16+)
- Markets with a signal: 1390
- Alerts attempted: 663 · delivered: 653 · delivery failed: 10
- Simulated fills (quote available, size not verified): 168
- Expired alerts: 485 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 548 markets, would have won 374, +501.75 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 606/653 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4669 · valid comparisons: 4278
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 263 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.64, typical gap $7.87, worst $359.05
- Coinbase would have named the wrong winner: 101/4278 (2.4%)
- Rounds settling within $10 of the target: 443, wrong winner 95 (21%)
- Rounds settling within $25 of the target: 1101, wrong winner 101 (9%)
- Rounds settling within $50 of the target: 1979, wrong winner 101 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 652 (goal: 300)
- Simulated paper trades: 168 · no-trade (expired/unconfirmed): 484
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 72/168 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -152.86 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 663
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 291/652 | 361 | 0 | +306.94 |
| 10s | 270/652 | 382 | 0 | +257.85 |
| 20s | 231/652 | 421 | 0 | +74.74 |
| 30s | 168/652 | 484 | 0 | -152.86 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 425 · loops: 701140 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
