# polybot report

Updated 2026-12-01 02:53 UTC | 7690 checkpoints logged | 7418 graded | 1564 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1516 settled rounds observed · 272 alerts (267 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 59/1479 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 81
2. **Model vs market accuracy (Brier, lower is better):** model 0.1581 vs market 0.1601 on 1516 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 134/267 · 10s 129/267 · 20s 116/267 · 30s 89/267
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 142 runs, stalls over 5s 19/234245 loops, longest BTC price gap 21.8s · checks with no market quote 176/7418 (book fallback used 3017) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 155/267 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 45, of which right 27/45. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1444 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1441 | 67.7% | 65.2% | +0.025 | +0.001 to +0.048 | $+357.42 | PASSES |
| Lean (bet the side BTC is on now) | 1444 | 67.4% | 67.3% | +0.001 | -0.022 to +0.025 | $+19.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 795 | 48.2% | 41.8% | +0.064 | +0.033 to +0.095 | $+508.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 376 | 63.8% | 51.7% | +0.121 | +0.072 to +0.169 | $+454.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2104 -> **model is sharper**

## 3:30 left (1493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1485 | 65.6% | 64.1% | +0.014 | -0.008 to +0.036 | $+214.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 1491 | 71.0% | 71.4% | -0.004 | -0.026 to +0.018 | $-59.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 885 | 38.5% | 35.5% | +0.031 | +0.002 to +0.059 | $+270.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 173 | 54.9% | 51.1% | +0.038 | -0.034 to +0.111 | $+65.81 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1877 vs market 0.1885 -> **model is sharper**

## 3:00 left (1498 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1486 | 66.2% | 63.0% | +0.033 | +0.012 to +0.053 | $+484.95 | PASSES |
| Lean (bet the side BTC is on now) | 1488 | 75.1% | 74.6% | +0.005 | -0.016 to +0.026 | $+69.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 963 | 33.7% | 30.8% | +0.030 | +0.005 to +0.055 | $+285.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 85 | 84.7% | 71.8% | +0.129 | +0.052 to +0.207 | $+110.01 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1677 vs market 0.1696 -> **model is sharper**

## 2:00 left (1502 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1409 | 60.4% | 58.3% | +0.021 | +0.002 to +0.040 | $+295.79 | PASSES |
| Lean (bet the side BTC is on now) | 1378 | 81.6% | 79.9% | +0.018 | -0.001 to +0.037 | $+243.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1130 | 22.5% | 20.8% | +0.017 | -0.003 to +0.036 | $+187.32 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1286 -> **market is sharper**

## 1:00 left (1481 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1108 | 48.8% | 46.7% | +0.022 | +0.003 to +0.040 | $+239.05 | PASSES |
| Lean (bet the side BTC is on now) | 918 | 84.5% | 81.1% | +0.034 | +0.012 to +0.056 | $+312.28 | PASSES |
| Edge (model beats the ask by 3c+) | 1316 | 14.0% | 11.6% | +0.024 | +0.010 to +0.038 | $+317.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0897 vs market 0.0925 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1564, bias $-0.02, sd $0.41 (set BASIS_SD near 0)
- spot at open: n=1563, bias $-6.35, sd $22.44 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1773 | 896 | 55% | 55% |
| 60%-70% | 1625 | 962 | 65% | 69% |
| 70%-80% | 1371 | 900 | 75% | 80% |
| 80%-90% | 2638 | 1139 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1516 | 7238 | 0.1581 | 0.1601 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1564 (1516 with decision logging, v16+)
- Markets with a signal: 601
- Alerts attempted: 272 · delivered: 267 · delivery failed: 5
- Simulated fills (quote available, size not verified): 89
- Expired alerts: 178 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 237 markets, would have won 155, +128.19 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 128 markets, would have won 98, +301.39 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 238/267 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1560 · valid comparisons: 1479
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 48 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.36, typical gap $5.22, worst $23.86
- Coinbase would have named the wrong winner: 59/1479 (4.0%)
- Rounds settling within $10 of the target: 207, wrong winner 55 (27%)
- Rounds settling within $25 of the target: 524, wrong winner 59 (11%)
- Rounds settling within $50 of the target: 874, wrong winner 59 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 267 (goal: 300)
- Simulated paper trades: 89 · no-trade (expired/unconfirmed): 178
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/89 = 43% vs break-even 46.0% (price paid + fee)
- Paper P&L after fees: -109.40 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 272
- Coinbase trade -> we received it: median 1023 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 134/267 | 133 | 0 | -59.52 |
| 10s | 129/267 | 138 | 0 | -76.05 |
| 20s | 116/267 | 151 | 0 | -55.65 |
| 30s | 89/267 | 178 | 0 | -109.40 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 142 · loops: 234245 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
