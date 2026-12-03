# polybot report

Updated 2026-12-03 00:16 UTC | 10247 checkpoints logged | 9907 graded | 2087 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2039 settled rounds observed · 326 alerts (320 delivered) · **103 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 73/1987 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 110
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1578 on 2039 rounds -> model sharper
3. **Simulated profit after fees:** -159.66 on 103 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.77 to +0.67
4. **Quote available at simulated tap (size not verified):** 5s 161/320 · 10s 152/320 · 20s 136/320 · 30s 103/320
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 191 runs, stalls over 5s 20/315086 loops, longest BTC price gap 21.8s · checks with no market quote 246/9975 (book fallback used 4093) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 103/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 103/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 191/320 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 103 tickets at every delay (right 42/103): 5s -175.65 · 10s -177.74 · 20s -172.49 · 30s -159.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1917 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1914 | 67.5% | 65.8% | +0.017 | -0.004 to +0.037 | $+321.38 | NO EDGE |
| Lean (bet the side BTC is on now) | 1917 | 67.6% | 68.1% | -0.005 | -0.025 to +0.016 | $-90.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1020 | 45.4% | 39.8% | +0.056 | +0.029 to +0.083 | $+568.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 440 | 63.0% | 51.4% | +0.115 | +0.070 to +0.160 | $+506.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2030 vs market 0.2081 -> **model is sharper**

## 3:30 left (2000 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1991 | 66.1% | 64.6% | +0.015 | -0.004 to +0.034 | $+299.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 1997 | 72.5% | 72.3% | +0.002 | -0.017 to +0.021 | $+33.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1181 | 36.2% | 33.3% | +0.029 | +0.005 to +0.054 | $+347.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 213 | 55.9% | 50.6% | +0.053 | -0.012 to +0.118 | $+112.89 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1847 -> **model is sharper**

## 3:00 left (2006 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1988 | 67.1% | 63.9% | +0.031 | +0.013 to +0.049 | $+617.04 | PASSES |
| Lean (bet the side BTC is on now) | 1991 | 75.9% | 75.6% | +0.003 | -0.015 to +0.021 | $+61.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1303 | 31.9% | 29.0% | +0.029 | +0.008 to +0.050 | $+377.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 86.4% | 71.9% | +0.145 | +0.078 to +0.212 | $+149.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1638 vs market 0.1650 -> **model is sharper**

## 2:00 left (2008 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1869 | 60.1% | 58.8% | +0.014 | -0.002 to +0.030 | $+259.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 1827 | 81.4% | 80.7% | +0.008 | -0.009 to +0.025 | $+144.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1527 | 20.6% | 19.4% | +0.012 | -0.004 to +0.028 | $+185.09 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1283 -> **market is sharper**

## 1:00 left (1976 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1458 | 48.2% | 45.6% | +0.026 | +0.010 to +0.042 | $+374.42 | PASSES |
| Lean (bet the side BTC is on now) | 1196 | 84.7% | 81.3% | +0.034 | +0.014 to +0.053 | $+400.97 | PASSES |
| Edge (model beats the ask by 3c+) | 1771 | 13.9% | 11.3% | +0.027 | +0.015 to +0.038 | $+469.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0920 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2087, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2086, bias $-5.57, sd $21.92 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2291 | 1158 | 55% | 56% |
| 60%-70% | 2145 | 1278 | 65% | 69% |
| 70%-80% | 1811 | 1200 | 75% | 81% |
| 80%-90% | 3649 | 1559 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2039 | 9727 | 0.1562 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2087 (2039 with decision logging, v16+)
- Markets with a signal: 724
- Alerts attempted: 326 · delivered: 320 · delivery failed: 6
- Simulated fills (quote available, size not verified): 103
- Expired alerts: 217 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 287 markets, would have won 186, +147.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 153 markets, would have won 117, +355.17 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 287/320 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2097 · valid comparisons: 1987
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 68 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.72, typical gap $5.00, worst $23.86
- Coinbase would have named the wrong winner: 73/1987 (3.7%)
- Rounds settling within $10 of the target: 268, wrong winner 68 (25%)
- Rounds settling within $25 of the target: 660, wrong winner 73 (11%)
- Rounds settling within $50 of the target: 1134, wrong winner 73 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 320 (goal: 300)
- Simulated paper trades: 103 · no-trade (expired/unconfirmed): 217
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/103 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -159.66 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 326
- Coinbase trade -> we received it: median 1005 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 161/320 | 159 | 0 | -3.97 |
| 10s | 152/320 | 168 | 0 | -39.19 |
| 20s | 136/320 | 184 | 0 | -64.92 |
| 30s | 103/320 | 217 | 0 | -159.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 191 · loops: 315086 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
