# polybot report

Updated 2026-12-12 20:26 UTC | 22989 checkpoints logged | 21799 graded | 4671 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4623 settled rounds observed · 685 alerts (675 delivered) · **176 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 107/4421 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 413
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1586 on 4623 rounds -> model sharper
3. **Simulated profit after fees:** -140.44 on 176 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.55 to +0.95
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 176 trades at the live 0.11 coefficient -155.60 · zero fee -44.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 310/675 · 10s 287/675 · 20s 244/675 · 30s 176/675
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 440 runs, stalls over 5s 40/725890 loops, longest BTC price gap 21.8s · checks with no market quote 1076/22717 (book fallback used 8452) · bad close samples 92 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 176/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 176/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 411/674 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 176 tickets at every delay (right 76/176): 5s -189.46 · 10s -195.59 · 20s -187.19 · 30s -140.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 134, of which right 91/134. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4116 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4076 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+113.93 | NO EDGE |
| Lean (bet the side BTC is on now) | 4079 | 67.7% | 67.7% | -0.000 | -0.014 to +0.014 | $-7.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2065 | 44.9% | 38.0% | +0.069 | +0.050 to +0.088 | $+1426.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 811 | 63.1% | 50.5% | +0.127 | +0.094 to +0.159 | $+1025.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2114 -> **model is sharper**

## 3:30 left (4371 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4319 | 66.3% | 64.4% | +0.019 | +0.006 to +0.032 | $+826.71 | PASSES |
| Lean (bet the side BTC is on now) | 4325 | 72.4% | 71.8% | +0.006 | -0.007 to +0.019 | $+254.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2497 | 38.0% | 32.9% | +0.051 | +0.034 to +0.068 | $+1272.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 488 | 62.7% | 51.5% | +0.112 | +0.071 to +0.154 | $+548.63 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (4421 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4346 | 66.5% | 63.4% | +0.030 | +0.018 to +0.042 | $+1318.78 | PASSES |
| Lean (bet the side BTC is on now) | 4352 | 75.6% | 75.3% | +0.004 | -0.009 to +0.016 | $+158.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2794 | 32.4% | 28.1% | +0.043 | +0.028 to +0.057 | $+1195.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 166 | 85.5% | 72.1% | +0.135 | +0.080 to +0.189 | $+223.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1690 -> **model is sharper**

## 2:00 left (4467 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4144 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+956.99 | PASSES |
| Lean (bet the side BTC is on now) | 4071 | 82.6% | 80.2% | +0.023 | +0.012 to +0.035 | $+954.48 | PASSES |
| Edge (model beats the ask by 3c+) | 3338 | 21.0% | 19.3% | +0.017 | +0.006 to +0.028 | $+574.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 112 | 91.1% | 73.2% | +0.179 | +0.125 to +0.232 | $+200.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1270 -> **market is sharper**

## 1:00 left (4424 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3271 | 49.4% | 46.2% | +0.032 | +0.022 to +0.043 | $+1055.84 | PASSES |
| Lean (bet the side BTC is on now) | 2691 | 87.1% | 81.6% | +0.055 | +0.043 to +0.068 | $+1486.06 | PASSES |
| Edge (model beats the ask by 3c+) | 3898 | 14.5% | 11.7% | +0.028 | +0.021 to +0.036 | $+1109.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0803 vs market 0.0877 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4637, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4636, bias $-3.41, sd $34.48 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5341 | 2720 | 55% | 57% |
| 60%-70% | 4848 | 2930 | 65% | 70% |
| 70%-80% | 3907 | 2629 | 75% | 83% |
| 80%-90% | 7692 | 3490 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4623 | 21619 | 0.1545 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4671 (4623 with decision logging, v16+)
- Markets with a signal: 1434
- Alerts attempted: 685 · delivered: 675 · delivery failed: 10
- Simulated fills (quote available, size not verified): 176
- Expired alerts: 499 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 569 markets, would have won 386, +501.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 253 markets, would have won 203, +704.33 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 627/675 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4834 · valid comparisons: 4421
- Missing/untrusted: 92 sampling gaps (>6s hole or <20 samples), 283 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.43, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 107/4421 (2.4%)
- Rounds settling within $10 of the target: 470, wrong winner 101 (21%)
- Rounds settling within $25 of the target: 1170, wrong winner 107 (9%)
- Rounds settling within $50 of the target: 2084, wrong winner 107 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 674 (goal: 300)
- Simulated paper trades: 176 · no-trade (expired/unconfirmed): 498
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 76/176 = 43% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -140.44 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 685
- Coinbase trade -> we received it: median 979 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 310/674 | 364 | 0 | +318.37 |
| 10s | 287/674 | 387 | 0 | +289.70 |
| 20s | 244/674 | 430 | 0 | +51.48 |
| 30s | 176/674 | 498 | 0 | -140.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 440 · loops: 725890 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
