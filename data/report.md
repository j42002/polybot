# polybot report

Updated 2026-11-29 04:44 UTC | 5087 checkpoints logged | 4880 graded | 1030 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 982 settled rounds observed · 177 alerts (172 delivered) · **50 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 36/960 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 51
2. **Model vs market accuracy (Brier, lower is better):** model 0.1590 vs market 0.1617 on 982 rounds -> model sharper
3. **Simulated profit after fees:** -4.40 on 50 trades of $10 · win rate 48% vs break-even 49%, 95% range per trade -3.31 to +3.14
4. **Quote available at simulated tap (size not verified):** 5s 67/172 · 10s 65/172 · 20s 58/172 · 30s 50/172
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 92 runs, stalls over 5s 15/151754 loops, longest BTC price gap 21.8s · checks with no market quote 110/4815 (book fallback used 1959) · bad close samples 22 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 50/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 50/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 105/172 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 50 tickets at every delay (right 24/50): 5s -12.65 · 10s -14.81 · 20s -2.34 · 30s -4.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 17, of which right 12/17. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 956 | 66.8% | 64.8% | +0.021 | -0.008 to +0.050 | $+199.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 958 | 67.0% | 67.0% | +0.000 | -0.029 to +0.030 | $+3.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 500 | 50.8% | 42.7% | +0.081 | +0.041 to +0.121 | $+403.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 241 | 65.1% | 52.0% | +0.132 | +0.071 to +0.192 | $+317.05 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2070 vs market 0.2148 -> **model is sharper**

## 3:30 left (977 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 972 | 66.5% | 63.4% | +0.031 | +0.004 to +0.058 | $+300.85 | PASSES |
| Lean (bet the side BTC is on now) | 977 | 70.2% | 71.0% | -0.008 | -0.035 to +0.020 | $-75.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 560 | 37.9% | 35.7% | +0.022 | -0.015 to +0.058 | $+121.33 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 119 | 54.6% | 51.9% | +0.027 | -0.061 to +0.115 | $+32.18 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1928 vs market 0.1930 -> **model is sharper**

## 3:00 left (983 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 980 | 65.1% | 62.5% | +0.026 | -0.000 to +0.052 | $+252.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 981 | 75.2% | 74.2% | +0.011 | -0.015 to +0.037 | $+104.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 609 | 34.6% | 31.4% | +0.033 | +0.001 to +0.065 | $+199.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 71.9% | +0.136 | +0.040 to +0.232 | $+74.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1696 vs market 0.1729 -> **model is sharper**

## 2:00 left (988 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 936 | 61.6% | 58.9% | +0.027 | +0.005 to +0.050 | $+254.15 | PASSES |
| Lean (bet the side BTC is on now) | 921 | 82.4% | 80.0% | +0.024 | +0.001 to +0.047 | $+220.18 | PASSES |
| Edge (model beats the ask by 3c+) | 731 | 22.7% | 21.0% | +0.017 | -0.007 to +0.041 | $+123.87 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 29 | 93.1% | 73.8% | +0.193 | +0.099 to +0.286 | $+55.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1254 -> **market is sharper**

## 1:00 left (974 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 733 | 49.0% | 47.7% | +0.013 | -0.010 to +0.036 | $+92.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 619 | 85.5% | 81.6% | +0.038 | +0.012 to +0.065 | $+237.99 | PASSES |
| Edge (model beats the ask by 3c+) | 861 | 14.9% | 11.9% | +0.030 | +0.012 to +0.048 | $+257.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0873 vs market 0.0930 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1030, bias $-0.04, sd $0.51 (set BASIS_SD near 1)
- spot at open: n=1030, bias $-4.47, sd $20.84 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1195 | 607 | 55% | 56% |
| 60%-70% | 1086 | 649 | 65% | 70% |
| 70%-80% | 917 | 598 | 75% | 80% |
| 80%-90% | 1671 | 734 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 982 | 4700 | 0.159 | 0.1617 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1030 (982 with decision logging, v16+)
- Markets with a signal: 393
- Alerts attempted: 177 · delivered: 172 · delivery failed: 5
- Simulated fills (quote available, size not verified): 50
- Expired alerts: 122 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 156 markets, would have won 103, +81.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 80 markets, would have won 60, +178.78 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 157/172 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1011 · valid comparisons: 960
- Missing/untrusted: 22 sampling gaps (>6s hole or <20 samples), 29 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.40, typical gap $4.19, worst $20.80
- Coinbase would have named the wrong winner: 36/960 (3.8%)
- Rounds settling within $10 of the target: 155, wrong winner 35 (23%)
- Rounds settling within $25 of the target: 376, wrong winner 36 (10%)
- Rounds settling within $50 of the target: 607, wrong winner 36 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 172 (goal: 300)
- Simulated paper trades: 50 · no-trade (expired/unconfirmed): 122
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 24/50 = 48% vs break-even 49.1% (price paid + fee)
- Paper P&L after fees: -4.40 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 177
- Coinbase trade -> we received it: median 1027 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 70 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 67/172 | 105 | 0 | +71.80 |
| 10s | 65/172 | 107 | 0 | +42.44 |
| 20s | 58/172 | 114 | 0 | +42.23 |
| 30s | 50/172 | 122 | 0 | -4.40 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 92 · loops: 151754 · loops over 5s: 15 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
