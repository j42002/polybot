# polybot report

Updated 2026-12-14 02:48 UTC | 24659 checkpoints logged | 23366 graded | 5008 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4960 settled rounds observed · 727 alerts (713 delivered) · **188 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 115/4744 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 442
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1588 on 4960 rounds -> model sharper
3. **Simulated profit after fees:** -83.81 on 188 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.13 to +1.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 188 trades at the live 0.11 coefficient -99.92 · zero fee +18.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 338/713 · 10s 312/713 · 20s 267/713 · 30s 188/713
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 472 runs, stalls over 5s 47/778669 loops, longest BTC price gap 21.8s · checks with no market quote 1176/24387 (book fallback used 9062) · bad close samples 99 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 188/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 188/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 436/712 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 188 tickets at every delay (right 85/188): 5s -140.15 · 10s -146.28 · 20s -139.73 · 30s -83.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 150, of which right 101/150. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4422 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4382 | 65.7% | 65.4% | +0.003 | -0.011 to +0.016 | $+118.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 4385 | 67.7% | 67.7% | +0.000 | -0.014 to +0.014 | $+3.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2201 | 45.0% | 38.2% | +0.069 | +0.050 to +0.087 | $+1507.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 858 | 63.4% | 50.6% | +0.128 | +0.096 to +0.160 | $+1098.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2114 -> **model is sharper**

## 3:30 left (4681 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4629 | 66.2% | 64.3% | +0.019 | +0.007 to +0.032 | $+884.39 | PASSES |
| Lean (bet the side BTC is on now) | 4635 | 72.5% | 71.7% | +0.007 | -0.005 to +0.020 | $+339.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2668 | 38.2% | 33.0% | +0.052 | +0.036 to +0.068 | $+1389.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 525 | 63.0% | 51.5% | +0.116 | +0.075 to +0.156 | $+606.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1888 -> **model is sharper**

## 3:00 left (4735 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4658 | 66.4% | 63.5% | +0.030 | +0.018 to +0.042 | $+1390.58 | PASSES |
| Lean (bet the side BTC is on now) | 4665 | 75.6% | 75.1% | +0.005 | -0.007 to +0.017 | $+220.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2987 | 32.7% | 28.3% | +0.044 | +0.030 to +0.058 | $+1323.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 178 | 84.3% | 72.1% | +0.122 | +0.068 to +0.176 | $+216.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1694 -> **model is sharper**

## 2:00 left (4784 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4452 | 61.7% | 59.4% | +0.022 | +0.012 to +0.033 | $+996.42 | PASSES |
| Lean (bet the side BTC is on now) | 4376 | 82.7% | 80.2% | +0.025 | +0.015 to +0.036 | $+1113.58 | PASSES |
| Edge (model beats the ask by 3c+) | 3572 | 21.1% | 19.5% | +0.015 | +0.005 to +0.026 | $+548.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 125 | 92.0% | 73.0% | +0.190 | +0.141 to +0.238 | $+236.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1267 -> **market is sharper**

## 1:00 left (4744 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3528 | 49.5% | 46.6% | +0.030 | +0.020 to +0.040 | $+1052.04 | PASSES |
| Lean (bet the side BTC is on now) | 2917 | 86.9% | 81.7% | +0.053 | +0.041 to +0.065 | $+1541.62 | PASSES |
| Edge (model beats the ask by 3c+) | 4174 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1206.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4974, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=4973, bias $-3.08, sd $33.53 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5761 | 2932 | 55% | 57% |
| 60%-70% | 5222 | 3158 | 65% | 71% |
| 70%-80% | 4184 | 2816 | 75% | 83% |
| 80%-90% | 8188 | 3732 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4960 | 23186 | 0.1547 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5008 (4960 with decision logging, v16+)
- Markets with a signal: 1532
- Alerts attempted: 727 · delivered: 713 · delivery failed: 14
- Simulated fills (quote available, size not verified): 188
- Expired alerts: 525 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 609 markets, would have won 414, +534.94 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 274 markets, would have won 220, +758.12 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 662/713 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5186 · valid comparisons: 4744
- Missing/untrusted: 99 sampling gaps (>6s hole or <20 samples), 305 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.06, typical gap $7.72, worst $359.05
- Coinbase would have named the wrong winner: 115/4744 (2.4%)
- Rounds settling within $10 of the target: 531, wrong winner 109 (21%)
- Rounds settling within $25 of the target: 1319, wrong winner 115 (9%)
- Rounds settling within $50 of the target: 2327, wrong winner 115 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 712 (goal: 300)
- Simulated paper trades: 188 · no-trade (expired/unconfirmed): 524
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/188 = 45% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -83.81 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 727
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 338/712 | 374 | 0 | +435.06 |
| 10s | 312/712 | 400 | 0 | +414.53 |
| 20s | 267/712 | 445 | 0 | +195.30 |
| 30s | 188/712 | 524 | 0 | -83.81 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 472 · loops: 778669 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
