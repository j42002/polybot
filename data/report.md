# polybot report

Updated 2026-12-10 00:09 UTC | 19392 checkpoints logged | 18681 graded | 3952 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3904 settled rounds observed · 587 alerts (579 delivered) · **152 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3729 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 313
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 3904 rounds -> model sharper
3. **Simulated profit after fees:** -168.43 on 152 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.98 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 152 trades at the live 0.11 coefficient -181.52 · zero fee -85.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 265/579 · 10s 245/579 · 20s 208/579 · 30s 152/579
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 368 runs, stalls over 5s 33/607107 loops, longest BTC price gap 21.8s · checks with no market quote 598/19120 (book fallback used 7351) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 152/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 152/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 351/578 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 152 tickets at every delay (right 64/152): 5s -207.50 · 10s -215.29 · 20s -202.61 · 30s -168.43. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 113, of which right 79/113. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3567 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3530 | 66.3% | 65.5% | +0.008 | -0.007 to +0.023 | $+270.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 3533 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+61.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1798 | 44.8% | 38.1% | +0.066 | +0.046 to +0.087 | $+1193.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 712 | 62.9% | 50.6% | +0.124 | +0.089 to +0.159 | $+880.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2115 -> **model is sharper**

## 3:30 left (3776 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3728 | 66.4% | 64.4% | +0.020 | +0.006 to +0.034 | $+739.13 | PASSES |
| Lean (bet the side BTC is on now) | 3734 | 72.8% | 71.7% | +0.011 | -0.003 to +0.025 | $+408.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2170 | 37.9% | 32.9% | +0.050 | +0.032 to +0.068 | $+1087.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 417 | 62.8% | 51.3% | +0.115 | +0.070 to +0.160 | $+481.03 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1831 vs market 0.1875 -> **model is sharper**

## 3:00 left (3800 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3733 | 67.0% | 63.8% | +0.032 | +0.019 to +0.045 | $+1189.79 | PASSES |
| Lean (bet the side BTC is on now) | 3737 | 75.9% | 75.4% | +0.006 | -0.007 to +0.019 | $+219.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2410 | 31.7% | 28.1% | +0.036 | +0.020 to +0.052 | $+867.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1671 -> **model is sharper**

## 2:00 left (3797 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3507 | 61.4% | 59.1% | +0.023 | +0.011 to +0.035 | $+814.04 | PASSES |
| Lean (bet the side BTC is on now) | 3439 | 82.2% | 80.3% | +0.020 | +0.008 to +0.032 | $+679.31 | PASSES |
| Edge (model beats the ask by 3c+) | 2854 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+434.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 90.5% | 73.1% | +0.175 | +0.115 to +0.234 | $+166.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1265 -> **market is sharper**

## 1:00 left (3741 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2751 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+936.93 | PASSES |
| Lean (bet the side BTC is on now) | 2250 | 86.5% | 81.3% | +0.052 | +0.038 to +0.066 | $+1170.45 | PASSES |
| Edge (model beats the ask by 3c+) | 3299 | 14.6% | 11.6% | +0.030 | +0.021 to +0.039 | $+989.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3921, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3920, bias $-4.07, sd $36.39 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4611 | 2326 | 55% | 57% |
| 60%-70% | 4131 | 2501 | 65% | 70% |
| 70%-80% | 3337 | 2237 | 75% | 82% |
| 80%-90% | 6591 | 2945 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3904 | 18501 | 0.1546 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3952 (3904 with decision logging, v16+)
- Markets with a signal: 1247
- Alerts attempted: 587 · delivered: 579 · delivery failed: 8
- Simulated fills (quote available, size not verified): 152
- Expired alerts: 427 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 496 markets, would have won 340, +457.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 231 markets, would have won 183, +618.64 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 536/579 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4042 · valid comparisons: 3729
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 204 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.34, typical gap $8.12, worst $359.05
- Coinbase would have named the wrong winner: 94/3729 (2.5%)
- Rounds settling within $10 of the target: 383, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 956, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1700, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 578 (goal: 300)
- Simulated paper trades: 152 · no-trade (expired/unconfirmed): 426
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 64/152 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -168.43 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 587
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1600 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 265/578 | 313 | 0 | +274.76 |
| 10s | 245/578 | 333 | 0 | +213.21 |
| 20s | 208/578 | 370 | 0 | +28.99 |
| 30s | 152/578 | 426 | 0 | -168.43 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 368 · loops: 607107 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
