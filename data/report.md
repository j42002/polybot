# polybot report

Updated 2026-12-01 18:34 UTC | 8581 checkpoints logged | 8298 graded | 1747 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1699 settled rounds observed · 295 alerts (289 delivered) · **96 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 63/1656 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1577 vs market 0.1602 on 1699 rounds -> model sharper
3. **Simulated profit after fees:** -103.93 on 96 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.41 to +1.25
4. **Quote available at simulated tap (size not verified):** 5s 147/289 · 10s 139/289 · 20s 125/289 · 30s 96/289
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 159 runs, stalls over 5s 20/262287 loops, longest BTC price gap 21.8s · checks with no market quote 186/8309 (book fallback used 3423) · bad close samples 37 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 96/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 96/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 169/288 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 96 tickets at every delay (right 41/96): 5s -122.32 · 10s -124.30 · 20s -117.12 · 30s -103.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 50, of which right 31/50. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1614 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1611 | 67.4% | 65.7% | +0.017 | -0.005 to +0.040 | $+281.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 1614 | 67.5% | 67.7% | -0.003 | -0.025 to +0.020 | $-43.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 880 | 46.9% | 41.0% | +0.060 | +0.030 to +0.089 | $+524.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 397 | 63.2% | 51.6% | +0.116 | +0.068 to +0.163 | $+459.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2101 -> **model is sharper**

## 3:30 left (1674 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1666 | 65.1% | 64.2% | +0.009 | -0.011 to +0.030 | $+157.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 1672 | 71.4% | 71.8% | -0.005 | -0.026 to +0.016 | $-80.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 994 | 38.0% | 34.7% | +0.034 | +0.007 to +0.060 | $+334.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 188 | 55.9% | 50.9% | +0.050 | -0.020 to +0.119 | $+93.62 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1871 vs market 0.1884 -> **model is sharper**

## 3:00 left (1678 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1666 | 67.1% | 63.3% | +0.038 | +0.019 to +0.058 | $+637.88 | PASSES |
| Lean (bet the side BTC is on now) | 1668 | 75.3% | 75.1% | +0.002 | -0.017 to +0.022 | $+41.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1079 | 33.6% | 30.2% | +0.035 | +0.011 to +0.058 | $+376.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 86.3% | 72.0% | +0.144 | +0.074 to +0.213 | $+136.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1685 -> **model is sharper**

## 2:00 left (1679 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1570 | 60.3% | 58.6% | +0.017 | -0.001 to +0.035 | $+266.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 1535 | 81.4% | 80.1% | +0.013 | -0.005 to +0.031 | $+202.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1265 | 22.0% | 20.3% | +0.017 | -0.001 to +0.035 | $+214.46 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 47 | 87.2% | 72.6% | +0.146 | +0.049 to +0.243 | $+68.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1296 -> **market is sharper**

## 1:00 left (1653 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1232 | 48.7% | 46.2% | +0.025 | +0.008 to +0.043 | $+311.49 | PASSES |
| Lean (bet the side BTC is on now) | 1018 | 84.8% | 81.2% | +0.036 | +0.015 to +0.057 | $+362.40 | PASSES |
| Edge (model beats the ask by 3c+) | 1472 | 14.1% | 11.4% | +0.027 | +0.014 to +0.040 | $+393.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0882 vs market 0.0926 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1747, bias $-0.02, sd $0.39 (set BASIS_SD near 0)
- spot at open: n=1746, bias $-6.12, sd $22.37 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1950 | 991 | 55% | 56% |
| 60%-70% | 1816 | 1077 | 65% | 69% |
| 70%-80% | 1527 | 1004 | 75% | 80% |
| 80%-90% | 2994 | 1287 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1699 | 8118 | 0.1577 | 0.1602 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1747 (1699 with decision logging, v16+)
- Markets with a signal: 646
- Alerts attempted: 295 · delivered: 289 · delivery failed: 6
- Simulated fills (quote available, size not verified): 96
- Expired alerts: 193 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 252 markets, would have won 166, +141.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 137 markets, would have won 106, +333.25 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 257/289 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1746 · valid comparisons: 1656
- Missing/untrusted: 37 sampling gaps (>6s hole or <20 samples), 53 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.14, typical gap $5.13, worst $23.86
- Coinbase would have named the wrong winner: 63/1656 (3.8%)
- Rounds settling within $10 of the target: 224, wrong winner 59 (26%)
- Rounds settling within $25 of the target: 570, wrong winner 63 (11%)
- Rounds settling within $50 of the target: 962, wrong winner 63 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 288 (goal: 300)
- Simulated paper trades: 96 · no-trade (expired/unconfirmed): 192
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/96 = 43% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -103.93 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 295
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1551 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 146/288 | 142 | 0 | -21.40 |
| 10s | 138/288 | 150 | 0 | -48.76 |
| 20s | 124/288 | 164 | 0 | -43.93 |
| 30s | 96/288 | 192 | 0 | -103.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 159 · loops: 262287 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
