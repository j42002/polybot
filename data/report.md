# polybot report

Updated 2026-11-29 14:54 UTC | 5660 checkpoints logged | 5447 graded | 1146 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1098 settled rounds observed · 199 alerts (194 delivered) · **61 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 42/1074 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 58
2. **Model vs market accuracy (Brier, lower is better):** model 0.1580 vs market 0.1604 on 1098 rounds -> model sharper
3. **Simulated profit after fees:** -21.33 on 61 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -3.33 to +2.63
4. **Quote available at simulated tap (size not verified):** 5s 84/194 · 10s 82/194 · 20s 75/194 · 30s 61/194
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 103 runs, stalls over 5s 19/169897 loops, longest BTC price gap 21.8s · checks with no market quote 116/5388 (book fallback used 2187) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 61/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 61/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 116/193 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 61 tickets at every delay (right 28/61): 5s -49.20 · 10s -51.36 · 20s -38.89 · 30s -21.33. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1073 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1070 | 67.9% | 65.0% | +0.030 | +0.002 to +0.057 | $+319.08 | PASSES |
| Lean (bet the side BTC is on now) | 1073 | 67.9% | 67.0% | +0.009 | -0.018 to +0.037 | $+101.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 571 | 50.6% | 42.9% | +0.077 | +0.040 to +0.114 | $+439.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 279 | 64.2% | 51.7% | +0.125 | +0.068 to +0.181 | $+347.70 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2116 -> **model is sharper**

## 3:30 left (1092 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1086 | 65.9% | 63.5% | +0.025 | -0.001 to +0.051 | $+269.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 1091 | 71.3% | 71.1% | +0.002 | -0.024 to +0.028 | $+19.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 627 | 38.6% | 36.0% | +0.026 | -0.008 to +0.060 | $+164.68 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 130 | 56.2% | 51.5% | +0.046 | -0.038 to +0.130 | $+60.27 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1897 vs market 0.1903 -> **model is sharper**

## 3:00 left (1098 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1093 | 65.3% | 62.8% | +0.026 | +0.001 to +0.050 | $+280.91 | PASSES |
| Lean (bet the side BTC is on now) | 1094 | 75.4% | 74.4% | +0.010 | -0.014 to +0.035 | $+111.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 692 | 34.1% | 31.3% | +0.029 | -0.001 to +0.058 | $+197.38 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1682 vs market 0.1698 -> **model is sharper**

## 2:00 left (1100 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1043 | 60.8% | 58.6% | +0.022 | +0.000 to +0.043 | $+226.34 | PASSES |
| Lean (bet the side BTC is on now) | 1023 | 82.2% | 80.1% | +0.021 | -0.001 to +0.043 | $+216.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 818 | 22.5% | 20.7% | +0.018 | -0.005 to +0.040 | $+145.56 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 32 | 90.6% | 74.2% | +0.164 | +0.062 to +0.266 | $+52.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1266 -> **market is sharper**

## 1:00 left (1084 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 821 | 48.4% | 47.2% | +0.011 | -0.011 to +0.033 | $+90.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 689 | 85.3% | 81.5% | +0.038 | +0.012 to +0.064 | $+261.86 | PASSES |
| Edge (model beats the ask by 3c+) | 958 | 14.5% | 11.6% | +0.029 | +0.012 to +0.045 | $+274.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0881 vs market 0.0937 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1146, bias $-0.03, sd $0.48 (set BASIS_SD near 0)
- spot at open: n=1145, bias $-5.02, sd $20.62 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1320 | 666 | 55% | 57% |
| 60%-70% | 1209 | 722 | 65% | 70% |
| 70%-80% | 1018 | 662 | 75% | 80% |
| 80%-90% | 1889 | 818 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1098 | 5267 | 0.158 | 0.1604 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1146 (1098 with decision logging, v16+)
- Markets with a signal: 444
- Alerts attempted: 199 · delivered: 194 · delivery failed: 5
- Simulated fills (quote available, size not verified): 61
- Expired alerts: 133 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 178 markets, would have won 116, +84.19 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 95 markets, would have won 71, +211.91 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 176/194 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1132 · valid comparisons: 1074
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 34 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.99, typical gap $4.56, worst $21.03
- Coinbase would have named the wrong winner: 42/1074 (3.9%)
- Rounds settling within $10 of the target: 170, wrong winner 41 (24%)
- Rounds settling within $25 of the target: 419, wrong winner 42 (10%)
- Rounds settling within $50 of the target: 680, wrong winner 42 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 193 (goal: 300)
- Simulated paper trades: 61 · no-trade (expired/unconfirmed): 132
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 28/61 = 46% vs break-even 47.3% (price paid + fee)
- Paper P&L after fees: -21.33 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 199
- Coinbase trade -> we received it: median 1001 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 84/193 | 109 | 0 | +64.20 |
| 10s | 82/193 | 111 | 0 | +34.84 |
| 20s | 75/193 | 118 | 0 | +34.63 |
| 30s | 61/193 | 132 | 0 | -21.33 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 103 · loops: 169897 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
