# polybot report

Updated 2026-11-29 17:40 UTC | 5817 checkpoints logged | 5602 graded | 1178 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1130 settled rounds observed · 202 alerts (197 delivered) · **63 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 43/1103 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 62
2. **Model vs market accuracy (Brier, lower is better):** model 0.1585 vs market 0.1605 on 1130 rounds -> model sharper
3. **Simulated profit after fees:** -17.36 on 63 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.22 to +2.66
4. **Quote available at simulated tap (size not verified):** 5s 87/197 · 10s 85/197 · 20s 78/197 · 30s 63/197
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 106 runs, stalls over 5s 19/174847 loops, longest BTC price gap 21.8s · checks with no market quote 118/5545 (book fallback used 2240) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 63/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 63/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 118/197 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 63 tickets at every delay (right 29/63): 5s -47.36 · 10s -49.52 · 20s -37.05 · 30s -17.36. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 24, of which right 18/24. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1101 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1098 | 67.9% | 65.1% | +0.028 | +0.001 to +0.055 | $+306.51 | PASSES |
| Lean (bet the side BTC is on now) | 1101 | 67.9% | 67.1% | +0.009 | -0.018 to +0.036 | $+97.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 584 | 49.8% | 42.7% | +0.071 | +0.035 to +0.108 | $+416.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 284 | 63.7% | 51.6% | +0.121 | +0.065 to +0.177 | $+344.14 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2054 vs market 0.2117 -> **model is sharper**

## 3:30 left (1123 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1117 | 65.8% | 63.5% | +0.023 | -0.002 to +0.049 | $+257.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 1122 | 71.2% | 71.2% | -0.000 | -0.026 to +0.025 | $-3.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 645 | 38.4% | 36.0% | +0.025 | -0.008 to +0.058 | $+160.92 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 131 | 55.7% | 51.6% | +0.041 | -0.043 to +0.125 | $+53.85 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1895 vs market 0.1900 -> **model is sharper**

## 3:00 left (1130 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1125 | 65.6% | 63.0% | +0.026 | +0.003 to +0.050 | $+297.46 | PASSES |
| Lean (bet the side BTC is on now) | 1126 | 75.3% | 74.5% | +0.008 | -0.016 to +0.032 | $+92.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 708 | 33.9% | 31.0% | +0.029 | -0.001 to +0.058 | $+204.34 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1683 vs market 0.1700 -> **model is sharper**

## 2:00 left (1132 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1074 | 60.6% | 58.6% | +0.020 | -0.002 to +0.041 | $+211.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 1054 | 82.0% | 80.1% | +0.019 | -0.003 to +0.041 | $+197.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 843 | 22.5% | 20.7% | +0.019 | -0.004 to +0.041 | $+159.08 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 32 | 90.6% | 74.2% | +0.164 | +0.062 to +0.266 | $+52.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1278 -> **market is sharper**

## 1:00 left (1116 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 840 | 48.6% | 47.4% | +0.012 | -0.009 to +0.033 | $+101.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 706 | 84.8% | 81.3% | +0.036 | +0.011 to +0.061 | $+253.26 | PASSES |
| Edge (model beats the ask by 3c+) | 985 | 14.3% | 11.6% | +0.027 | +0.011 to +0.044 | $+268.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0891 vs market 0.0934 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1178, bias $-0.03, sd $0.48 (set BASIS_SD near 0)
- spot at open: n=1177, bias $-5.21, sd $20.49 (set BASIS_SD near 20)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1355 | 685 | 55% | 57% |
| 60%-70% | 1240 | 741 | 65% | 70% |
| 70%-80% | 1047 | 683 | 75% | 80% |
| 80%-90% | 1949 | 843 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1130 | 5422 | 0.1585 | 0.1605 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1178 (1130 with decision logging, v16+)
- Markets with a signal: 450
- Alerts attempted: 202 · delivered: 197 · delivery failed: 5
- Simulated fills (quote available, size not verified): 63
- Expired alerts: 134 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 179 markets, would have won 116, +79.25 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 96 markets, would have won 71, +207.48 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 178/197 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1165 · valid comparisons: 1103
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 35 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.14, typical gap $4.62, worst $21.03
- Coinbase would have named the wrong winner: 43/1103 (3.9%)
- Rounds settling within $10 of the target: 173, wrong winner 42 (24%)
- Rounds settling within $25 of the target: 428, wrong winner 43 (10%)
- Rounds settling within $50 of the target: 697, wrong winner 43 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 197 (goal: 300)
- Simulated paper trades: 63 · no-trade (expired/unconfirmed): 134
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 29/63 = 46% vs break-even 47.4% (price paid + fee)
- Paper P&L after fees: -17.36 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 202
- Coinbase trade -> we received it: median 1011 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 87/197 | 110 | 0 | +80.47 |
| 10s | 85/197 | 112 | 0 | +51.11 |
| 20s | 78/197 | 119 | 0 | +50.90 |
| 30s | 63/197 | 134 | 0 | -17.36 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 106 · loops: 174847 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
