# polybot report

Updated 2026-11-29 05:39 UTC | 5137 checkpoints logged | 4930 graded | 1040 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 992 settled rounds observed · 179 alerts (174 delivered) · **52 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 36/969 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 53
2. **Model vs market accuracy (Brier, lower is better):** model 0.1590 vs market 0.1618 on 992 rounds -> model sharper
3. **Simulated profit after fees:** -5.14 on 52 trades of $10 · win rate 48% vs break-even 49%, 95% range per trade -3.25 to +3.05
4. **Quote available at simulated tap (size not verified):** 5s 69/174 · 10s 67/174 · 20s 60/174 · 30s 52/174
5. **Max drawdown:** -63.19
6. **Loop health and missing data:** 93 runs, stalls over 5s 15/153404 loops, longest BTC price gap 21.8s · checks with no market quote 110/4865 (book fallback used 1977) · bad close samples 23 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 52/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 52/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 106/174 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 52 tickets at every delay (right 25/52): 5s -13.26 · 10s -15.42 · 20s -2.95 · 30s -5.14. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 17, of which right 12/17. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (968 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 966 | 66.9% | 64.8% | +0.021 | -0.008 to +0.050 | $+199.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 968 | 66.9% | 67.0% | -0.001 | -0.030 to +0.029 | $-5.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 504 | 50.8% | 42.6% | +0.081 | +0.042 to +0.121 | $+410.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 243 | 65.0% | 52.0% | +0.131 | +0.070 to +0.191 | $+317.48 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2073 vs market 0.2152 -> **model is sharper**

## 3:30 left (987 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 982 | 66.6% | 63.4% | +0.032 | +0.004 to +0.059 | $+311.95 | PASSES |
| Lean (bet the side BTC is on now) | 987 | 70.4% | 71.0% | -0.006 | -0.033 to +0.022 | $-56.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 564 | 38.1% | 35.7% | +0.024 | -0.012 to +0.061 | $+138.13 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 119 | 54.6% | 51.9% | +0.027 | -0.061 to +0.115 | $+32.18 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1926 vs market 0.1931 -> **model is sharper**

## 3:00 left (993 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 990 | 65.4% | 62.7% | +0.027 | +0.001 to +0.052 | $+263.14 | PASSES |
| Lean (bet the side BTC is on now) | 991 | 75.4% | 74.2% | +0.012 | -0.014 to +0.037 | $+115.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 615 | 34.6% | 31.3% | +0.033 | +0.001 to +0.065 | $+205.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 71.9% | +0.136 | +0.040 to +0.232 | $+74.79 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1694 vs market 0.1727 -> **model is sharper**

## 2:00 left (998 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 946 | 61.6% | 59.0% | +0.026 | +0.004 to +0.049 | $+246.31 | PASSES |
| Lean (bet the side BTC is on now) | 931 | 82.4% | 80.1% | +0.023 | +0.000 to +0.046 | $+213.75 | PASSES |
| Edge (model beats the ask by 3c+) | 739 | 22.6% | 20.9% | +0.017 | -0.007 to +0.041 | $+126.85 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 29 | 93.1% | 73.8% | +0.193 | +0.099 to +0.286 | $+55.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1252 -> **market is sharper**

## 1:00 left (984 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 741 | 48.9% | 47.5% | +0.014 | -0.009 to +0.037 | $+101.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 626 | 85.6% | 81.6% | +0.040 | +0.013 to +0.067 | $+249.94 | PASSES |
| Edge (model beats the ask by 3c+) | 871 | 14.8% | 11.8% | +0.030 | +0.013 to +0.048 | $+263.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0871 vs market 0.0933 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1040, bias $-0.04, sd $0.51 (set BASIS_SD near 1)
- spot at open: n=1040, bias $-4.47, sd $20.76 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1206 | 612 | 55% | 57% |
| 60%-70% | 1094 | 653 | 65% | 70% |
| 70%-80% | 929 | 605 | 75% | 80% |
| 80%-90% | 1690 | 741 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 992 | 4750 | 0.159 | 0.1618 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1040 (992 with decision logging, v16+)
- Markets with a signal: 395
- Alerts attempted: 179 · delivered: 174 · delivery failed: 5
- Simulated fills (quote available, size not verified): 52
- Expired alerts: 122 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 156 markets, would have won 103, +81.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 80 markets, would have won 60, +178.78 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 159/174 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1022 · valid comparisons: 969
- Missing/untrusted: 23 sampling gaps (>6s hole or <20 samples), 30 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.44, typical gap $4.21, worst $20.80
- Coinbase would have named the wrong winner: 36/969 (3.7%)
- Rounds settling within $10 of the target: 156, wrong winner 35 (22%)
- Rounds settling within $25 of the target: 382, wrong winner 36 (9%)
- Rounds settling within $50 of the target: 613, wrong winner 36 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 174 (goal: 300)
- Simulated paper trades: 52 · no-trade (expired/unconfirmed): 122
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 25/52 = 48% vs break-even 48.8% (price paid + fee)
- Paper P&L after fees: -5.14 at $10 a trade · max drawdown: -63.19

## Ticket speed (measured, not assumed)

- Tickets: 179
- Coinbase trade -> we received it: median 1027 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 69 ms (worst 240)
- Decision -> Discord accepted: median 1538 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 69/174 | 105 | 0 | +71.19 |
| 10s | 67/174 | 107 | 0 | +41.83 |
| 20s | 60/174 | 114 | 0 | +41.62 |
| 30s | 52/174 | 122 | 0 | -5.14 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 93 · loops: 153404 · loops over 5s: 15 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
