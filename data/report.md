# polybot report

Updated 2026-11-29 23:12 UTC | 6124 checkpoints logged | 5897 graded | 1241 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1193 settled rounds observed · 215 alerts (210 delivered) · **69 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 48/1165 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1595 vs market 0.1623 on 1193 rounds -> model sharper
3. **Simulated profit after fees:** -10.19 on 69 trades of $10 · win rate 46% vs break-even 47%, 95% range per trade -2.96 to +2.67
4. **Quote available at simulated tap (size not verified):** 5s 97/210 · 10s 95/210 · 20s 86/210 · 30s 69/210
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 112 runs, stalls over 5s 19/184747 loops, longest BTC price gap 21.8s · checks with no market quote 127/5852 (book fallback used 2367) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 69/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 69/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 123/210 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 69 tickets at every delay (right 32/69): 5s -38.88 · 10s -40.93 · 20s -29.81 · 30s -10.19. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 28, of which right 19/28. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1158 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1155 | 67.5% | 64.9% | +0.026 | -0.000 to +0.053 | $+303.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 1158 | 67.1% | 67.0% | +0.001 | -0.025 to +0.028 | $+15.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 615 | 49.6% | 42.5% | +0.071 | +0.035 to +0.106 | $+434.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 304 | 63.2% | 51.3% | +0.118 | +0.064 to +0.173 | $+359.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2059 vs market 0.2120 -> **model is sharper**

## 3:30 left (1182 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1175 | 65.1% | 63.5% | +0.016 | -0.009 to +0.041 | $+188.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 1180 | 70.7% | 71.1% | -0.004 | -0.029 to +0.021 | $-51.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 684 | 39.0% | 36.1% | +0.029 | -0.003 to +0.062 | $+200.60 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 138 | 55.1% | 51.6% | +0.034 | -0.048 to +0.116 | $+47.29 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1903 vs market 0.1919 -> **model is sharper**

## 3:00 left (1189 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1182 | 65.5% | 62.8% | +0.027 | +0.004 to +0.051 | $+319.40 | PASSES |
| Lean (bet the side BTC is on now) | 1183 | 75.1% | 74.4% | +0.006 | -0.017 to +0.030 | $+76.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 748 | 34.6% | 31.1% | +0.035 | +0.006 to +0.064 | $+262.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 67 | 83.6% | 71.8% | +0.118 | +0.028 to +0.207 | $+78.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1688 vs market 0.1720 -> **model is sharper**

## 2:00 left (1192 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1128 | 60.3% | 58.5% | +0.018 | -0.003 to +0.039 | $+206.55 | NO EDGE |
| Lean (bet the side BTC is on now) | 1106 | 81.6% | 79.9% | +0.016 | -0.005 to +0.038 | $+178.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 883 | 22.5% | 20.9% | +0.017 | -0.006 to +0.039 | $+146.75 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 34 | 85.3% | 73.8% | +0.115 | -0.002 to +0.232 | $+39.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1312 vs market 0.1297 -> **market is sharper**

## 1:00 left (1176 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 889 | 48.5% | 47.1% | +0.014 | -0.007 to +0.035 | $+124.15 | NO EDGE |
| Lean (bet the side BTC is on now) | 745 | 84.4% | 81.0% | +0.034 | +0.009 to +0.059 | $+254.66 | PASSES |
| Edge (model beats the ask by 3c+) | 1035 | 14.6% | 11.7% | +0.029 | +0.013 to +0.045 | $+299.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0903 vs market 0.0960 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1241, bias $-0.03, sd $0.46 (set BASIS_SD near 0)
- spot at open: n=1240, bias $-5.43, sd $21.00 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1438 | 724 | 55% | 56% |
| 60%-70% | 1303 | 777 | 65% | 69% |
| 70%-80% | 1086 | 712 | 75% | 79% |
| 80%-90% | 2059 | 887 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1193 | 5717 | 0.1595 | 0.1623 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1241 (1193 with decision logging, v16+)
- Markets with a signal: 478
- Alerts attempted: 215 · delivered: 210 · delivery failed: 5
- Simulated fills (quote available, size not verified): 69
- Expired alerts: 141 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 189 markets, would have won 123, +93.60 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 103 markets, would have won 75, +214.29 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 190/210 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1231 · valid comparisons: 1165
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 39 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.47, typical gap $4.93, worst $23.86
- Coinbase would have named the wrong winner: 48/1165 (4.1%)
- Rounds settling within $10 of the target: 183, wrong winner 47 (26%)
- Rounds settling within $25 of the target: 452, wrong winner 48 (11%)
- Rounds settling within $50 of the target: 730, wrong winner 48 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 210 (goal: 300)
- Simulated paper trades: 69 · no-trade (expired/unconfirmed): 141
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 32/69 = 46% vs break-even 47.5% (price paid + fee)
- Paper P&L after fees: -10.19 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 215
- Coinbase trade -> we received it: median 1001 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 97/210 | 113 | 0 | +63.74 |
| 10s | 95/210 | 115 | 0 | +34.49 |
| 20s | 86/210 | 124 | 0 | +53.92 |
| 30s | 69/210 | 141 | 0 | -10.19 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 112 · loops: 184747 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
