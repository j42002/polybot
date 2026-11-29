# polybot report

Updated 2026-11-29 06:35 UTC | 5187 checkpoints logged | 4980 graded | 1050 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1002 settled rounds observed · 180 alerts (175 delivered) · **53 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 37/977 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 56
2. **Model vs market accuracy (Brier, lower is better):** model 0.1585 vs market 0.1614 on 1002 rounds -> model sharper
3. **Simulated profit after fees:** -15.93 on 53 trades of $10 · win rate 47% vs break-even 48%, 95% range per trade -3.42 to +2.81
4. **Quote available at simulated tap (size not verified):** 5s 70/175 · 10s 68/175 · 20s 61/175 · 30s 53/175
5. **Max drawdown:** -64.06
6. **Loop health and missing data:** 94 runs, stalls over 5s 18/155049 loops, longest BTC price gap 21.8s · checks with no market quote 110/4915 (book fallback used 1995) · bad close samples 24 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 53/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 53/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 106/175 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 53 tickets at every delay (right 25/53): 5s -24.05 · 10s -26.21 · 20s -13.74 · 30s -15.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 17, of which right 12/17. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (978 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 975 | 67.0% | 64.9% | +0.021 | -0.008 to +0.050 | $+203.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 978 | 67.3% | 67.0% | +0.002 | -0.027 to +0.031 | $+22.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 512 | 50.4% | 42.5% | +0.079 | +0.040 to +0.118 | $+404.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 243 | 65.0% | 52.0% | +0.131 | +0.070 to +0.191 | $+317.48 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2067 vs market 0.2143 -> **model is sharper**

## 3:30 left (997 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 992 | 66.4% | 63.4% | +0.030 | +0.003 to +0.057 | $+296.70 | PASSES |
| Lean (bet the side BTC is on now) | 997 | 70.7% | 71.0% | -0.003 | -0.030 to +0.024 | $-28.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 574 | 38.2% | 35.7% | +0.025 | -0.011 to +0.061 | $+142.56 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 124 | 54.8% | 51.7% | +0.032 | -0.054 to +0.118 | $+39.33 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1919 vs market 0.1925 -> **model is sharper**

## 3:00 left (1003 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1000 | 65.4% | 62.7% | +0.027 | +0.002 to +0.053 | $+271.44 | PASSES |
| Lean (bet the side BTC is on now) | 1001 | 75.5% | 74.2% | +0.013 | -0.013 to +0.039 | $+130.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 625 | 34.7% | 31.4% | +0.033 | +0.002 to +0.065 | $+208.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 71.9% | +0.136 | +0.040 to +0.232 | $+74.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1689 vs market 0.1719 -> **model is sharper**

## 2:00 left (1008 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 956 | 61.4% | 58.9% | +0.025 | +0.002 to +0.047 | $+238.02 | PASSES |
| Lean (bet the side BTC is on now) | 940 | 82.4% | 80.0% | +0.024 | +0.001 to +0.047 | $+225.89 | PASSES |
| Edge (model beats the ask by 3c+) | 746 | 22.7% | 20.8% | +0.018 | -0.005 to +0.042 | $+137.86 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 29 | 93.1% | 73.8% | +0.193 | +0.099 to +0.286 | $+55.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1268 vs market 0.1253 -> **market is sharper**

## 1:00 left (994 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 751 | 48.5% | 47.3% | +0.011 | -0.011 to +0.034 | $+84.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 632 | 85.6% | 81.6% | +0.040 | +0.013 to +0.066 | $+251.82 | PASSES |
| Edge (model beats the ask by 3c+) | 880 | 14.9% | 11.8% | +0.031 | +0.013 to +0.048 | $+270.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0872 vs market 0.0935 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1050, bias $-0.04, sd $0.50 (set BASIS_SD near 1)
- spot at open: n=1049, bias $-4.54, sd $20.69 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1219 | 619 | 55% | 57% |
| 60%-70% | 1108 | 660 | 65% | 70% |
| 70%-80% | 937 | 611 | 75% | 80% |
| 80%-90% | 1705 | 746 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1002 | 4800 | 0.1585 | 0.1614 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1050 (1002 with decision logging, v16+)
- Markets with a signal: 400
- Alerts attempted: 180 · delivered: 175 · delivery failed: 5
- Simulated fills (quote available, size not verified): 53
- Expired alerts: 122 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 158 markets, would have won 104, +81.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 82 markets, would have won 62, +189.51 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 160/175 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1033 · valid comparisons: 977
- Missing/untrusted: 24 sampling gaps (>6s hole or <20 samples), 32 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.51, typical gap $4.26, worst $20.80
- Coinbase would have named the wrong winner: 37/977 (3.8%)
- Rounds settling within $10 of the target: 159, wrong winner 36 (23%)
- Rounds settling within $25 of the target: 385, wrong winner 37 (10%)
- Rounds settling within $50 of the target: 619, wrong winner 37 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 175 (goal: 300)
- Simulated paper trades: 53 · no-trade (expired/unconfirmed): 122
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 25/53 = 47% vs break-even 48.2% (price paid + fee)
- Paper P&L after fees: -15.93 at $10 a trade · max drawdown: -64.06

## Ticket speed (measured, not assumed)

- Tickets: 180
- Coinbase trade -> we received it: median 1027 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 70 ms (worst 240)
- Decision -> Discord accepted: median 1538 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 70/175 | 105 | 0 | +60.40 |
| 10s | 68/175 | 107 | 0 | +31.04 |
| 20s | 61/175 | 114 | 0 | +30.83 |
| 30s | 53/175 | 122 | 0 | -15.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 94 · loops: 155049 · loops over 5s: 18 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
