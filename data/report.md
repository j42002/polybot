# polybot report

Updated 2026-11-29 10:17 UTC | 5391 checkpoints logged | 5181 graded | 1091 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1043 settled rounds observed · 192 alerts (187 delivered) · **59 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 40/1018 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 59
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1608 on 1043 rounds -> model sharper
3. **Simulated profit after fees:** -0.03 on 59 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.04 to +3.04
4. **Quote available at simulated tap (size not verified):** 5s 82/187 · 10s 80/187 · 20s 73/187 · 30s 59/187
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 98 runs, stalls over 5s 18/161648 loops, longest BTC price gap 21.8s · checks with no market quote 110/5119 (book fallback used 2078) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 59/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 59/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 114/187 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 59 tickets at every delay (right 28/59): 5s -28.01 · 10s -30.17 · 20s -17.70 · 30s -0.03. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1019 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1016 | 67.5% | 64.9% | +0.026 | -0.002 to +0.054 | $+265.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 1019 | 67.9% | 67.0% | +0.009 | -0.019 to +0.038 | $+94.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 541 | 51.4% | 43.2% | +0.082 | +0.044 to +0.120 | $+443.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 265 | 65.3% | 52.1% | +0.132 | +0.074 to +0.190 | $+349.21 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2050 vs market 0.2130 -> **model is sharper**

## 3:30 left (1037 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1032 | 66.4% | 63.5% | +0.029 | +0.002 to +0.055 | $+296.42 | PASSES |
| Lean (bet the side BTC is on now) | 1037 | 71.2% | 71.2% | +0.000 | -0.026 to +0.027 | $+0.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 597 | 38.2% | 36.0% | +0.022 | -0.013 to +0.057 | $+133.66 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 126 | 54.8% | 51.8% | +0.030 | -0.055 to +0.115 | $+37.90 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1900 vs market 0.1902 -> **model is sharper**

## 3:00 left (1043 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1040 | 65.2% | 62.6% | +0.026 | +0.001 to +0.051 | $+273.07 | PASSES |
| Lean (bet the side BTC is on now) | 1041 | 75.6% | 74.2% | +0.014 | -0.011 to +0.039 | $+141.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 657 | 34.7% | 31.6% | +0.031 | +0.000 to +0.062 | $+203.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 62 | 83.9% | 71.9% | +0.120 | +0.027 to +0.212 | $+74.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1685 vs market 0.1708 -> **model is sharper**

## 2:00 left (1048 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 994 | 61.1% | 58.7% | +0.024 | +0.002 to +0.046 | $+238.56 | PASSES |
| Lean (bet the side BTC is on now) | 977 | 82.4% | 80.1% | +0.023 | +0.001 to +0.046 | $+228.45 | PASSES |
| Edge (model beats the ask by 3c+) | 779 | 22.8% | 20.9% | +0.019 | -0.004 to +0.043 | $+149.80 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 31 | 90.3% | 74.0% | +0.163 | +0.058 to +0.269 | $+50.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1262 -> **market is sharper**

## 1:00 left (1034 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 783 | 48.3% | 47.2% | +0.010 | -0.012 to +0.033 | $+82.18 | NO EDGE |
| Lean (bet the side BTC is on now) | 658 | 85.3% | 81.1% | +0.041 | +0.015 to +0.067 | $+270.76 | PASSES |
| Edge (model beats the ask by 3c+) | 911 | 15.0% | 11.9% | +0.032 | +0.014 to +0.049 | $+288.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0879 vs market 0.0947 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1091, bias $-0.03, sd $0.49 (set BASIS_SD near 0)
- spot at open: n=1090, bias $-4.94, sd $20.64 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1256 | 636 | 55% | 57% |
| 60%-70% | 1146 | 684 | 65% | 70% |
| 70%-80% | 976 | 633 | 75% | 80% |
| 80%-90% | 1792 | 776 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1043 | 5001 | 0.1579 | 0.1608 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1091 (1043 with decision logging, v16+)
- Markets with a signal: 426
- Alerts attempted: 192 · delivered: 187 · delivery failed: 5
- Simulated fills (quote available, size not verified): 59
- Expired alerts: 128 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 167 markets, would have won 109, +71.91 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 91 markets, would have won 68, +200.03 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 170/187 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1077 · valid comparisons: 1018
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 35 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.88, typical gap $4.58, worst $21.03
- Coinbase would have named the wrong winner: 40/1018 (3.9%)
- Rounds settling within $10 of the target: 166, wrong winner 39 (23%)
- Rounds settling within $25 of the target: 402, wrong winner 40 (10%)
- Rounds settling within $50 of the target: 650, wrong winner 40 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 187 (goal: 300)
- Simulated paper trades: 59 · no-trade (expired/unconfirmed): 128
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 28/59 = 47% vs break-even 47.8% (price paid + fee)
- Paper P&L after fees: -0.03 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 192
- Coinbase trade -> we received it: median 1011 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 70 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 82/187 | 105 | 0 | +85.39 |
| 10s | 80/187 | 107 | 0 | +56.03 |
| 20s | 73/187 | 114 | 0 | +55.82 |
| 30s | 59/187 | 128 | 0 | -0.03 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 98 · loops: 161648 · loops over 5s: 18 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
