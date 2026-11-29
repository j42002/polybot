# polybot report

Updated 2026-11-29 18:35 UTC | 5867 checkpoints logged | 5651 graded | 1188 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1140 settled rounds observed · 204 alerts (199 delivered) · **64 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 43/1112 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 64
2. **Model vs market accuracy (Brier, lower is better):** model 0.1591 vs market 0.1610 on 1140 rounds -> model sharper
3. **Simulated profit after fees:** -27.72 on 64 trades of $10 · win rate 45% vs break-even 48%, 95% range per trade -3.34 to +2.48
4. **Quote available at simulated tap (size not verified):** 5s 89/199 · 10s 87/199 · 20s 79/199 · 30s 64/199
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 107 runs, stalls over 5s 19/176497 loops, longest BTC price gap 21.8s · checks with no market quote 119/5595 (book fallback used 2256) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 64/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 64/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 118/199 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 64 tickets at every delay (right 29/64): 5s -57.83 · 10s -59.88 · 20s -47.41 · 30s -27.72. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 25, of which right 18/25. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1110 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1107 | 67.8% | 65.1% | +0.026 | -0.000 to +0.053 | $+293.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 1110 | 67.8% | 67.1% | +0.008 | -0.019 to +0.035 | $+84.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 588 | 49.7% | 42.7% | +0.069 | +0.033 to +0.106 | $+408.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 286 | 63.6% | 51.7% | +0.120 | +0.064 to +0.176 | $+342.40 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2054 vs market 0.2114 -> **model is sharper**

## 3:30 left (1133 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1127 | 65.7% | 63.6% | +0.021 | -0.005 to +0.046 | $+234.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 1132 | 71.1% | 71.3% | -0.002 | -0.027 to +0.023 | $-22.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 653 | 38.3% | 35.9% | +0.024 | -0.009 to +0.057 | $+156.27 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 132 | 55.3% | 51.6% | +0.037 | -0.047 to +0.121 | $+48.61 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1897 vs market 0.1899 -> **model is sharper**

## 3:00 left (1140 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1134 | 65.6% | 63.0% | +0.026 | +0.002 to +0.050 | $+294.39 | PASSES |
| Lean (bet the side BTC is on now) | 1135 | 75.2% | 74.5% | +0.007 | -0.017 to +0.031 | $+79.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 716 | 33.9% | 31.0% | +0.030 | +0.001 to +0.059 | $+213.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1686 vs market 0.1706 -> **model is sharper**

## 2:00 left (1142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1083 | 60.4% | 58.4% | +0.020 | -0.001 to +0.041 | $+216.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 1061 | 81.7% | 80.1% | +0.016 | -0.006 to +0.038 | $+172.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 851 | 22.4% | 20.6% | +0.018 | -0.004 to +0.041 | $+155.51 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 33 | 87.9% | 74.1% | +0.137 | +0.025 to +0.249 | $+45.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1290 -> **market is sharper**

## 1:00 left (1126 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 847 | 48.6% | 47.2% | +0.014 | -0.007 to +0.035 | $+119.36 | NO EDGE |
| Lean (bet the side BTC is on now) | 710 | 84.8% | 81.2% | +0.036 | +0.011 to +0.061 | $+256.34 | PASSES |
| Edge (model beats the ask by 3c+) | 994 | 14.3% | 11.5% | +0.027 | +0.011 to +0.044 | $+272.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0894 vs market 0.0942 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1188, bias $-0.03, sd $0.47 (set BASIS_SD near 0)
- spot at open: n=1187, bias $-5.19, sd $20.44 (set BASIS_SD near 20)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1363 | 690 | 55% | 57% |
| 60%-70% | 1247 | 745 | 65% | 70% |
| 70%-80% | 1060 | 690 | 75% | 79% |
| 80%-90% | 1970 | 851 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1140 | 5471 | 0.1591 | 0.161 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1188 (1140 with decision logging, v16+)
- Markets with a signal: 453
- Alerts attempted: 204 · delivered: 199 · delivery failed: 5
- Simulated fills (quote available, size not verified): 64
- Expired alerts: 135 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 180 markets, would have won 116, +72.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 96 markets, would have won 71, +207.48 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 180/199 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1176 · valid comparisons: 1112
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 37 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.15, typical gap $4.62, worst $21.03
- Coinbase would have named the wrong winner: 43/1112 (3.9%)
- Rounds settling within $10 of the target: 173, wrong winner 42 (24%)
- Rounds settling within $25 of the target: 431, wrong winner 43 (10%)
- Rounds settling within $50 of the target: 701, wrong winner 43 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 199 (goal: 300)
- Simulated paper trades: 64 · no-trade (expired/unconfirmed): 135
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 29/64 = 45% vs break-even 47.6% (price paid + fee)
- Paper P&L after fees: -27.72 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 204
- Coinbase trade -> we received it: median 1011 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 89/199 | 110 | 0 | +59.48 |
| 10s | 87/199 | 112 | 0 | +30.23 |
| 20s | 79/199 | 120 | 0 | +40.54 |
| 30s | 64/199 | 135 | 0 | -27.72 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 107 · loops: 176497 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
