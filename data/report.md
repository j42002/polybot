# polybot report

Updated 2026-12-01 11:11 UTC | 8157 checkpoints logged | 7881 graded | 1658 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1610 settled rounds observed · 283 alerts (277 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1568 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1581 vs market 0.1603 on 1610 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 142/277 · 10s 136/277 · 20s 122/277 · 30s 94/277
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 151 runs, stalls over 5s 20/249089 loops, longest BTC price gap 21.8s · checks with no market quote 178/7885 (book fallback used 3226) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 161/277 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1534 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1531 | 67.7% | 65.5% | +0.022 | -0.001 to +0.045 | $+338.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 1534 | 67.5% | 67.6% | -0.000 | -0.023 to +0.023 | $-5.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 840 | 47.6% | 41.4% | +0.063 | +0.032 to +0.093 | $+525.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 385 | 63.6% | 51.6% | +0.120 | +0.072 to +0.168 | $+462.67 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2105 -> **model is sharper**

## 3:30 left (1587 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1579 | 65.4% | 64.2% | +0.012 | -0.010 to +0.033 | $+184.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 1585 | 71.0% | 71.7% | -0.008 | -0.029 to +0.014 | $-120.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 944 | 38.3% | 34.8% | +0.035 | +0.008 to +0.063 | $+331.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 179 | 54.2% | 50.9% | +0.033 | -0.038 to +0.104 | $+58.94 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1873 vs market 0.1885 -> **model is sharper**

## 3:00 left (1592 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1580 | 66.3% | 62.9% | +0.034 | +0.014 to +0.054 | $+534.96 | PASSES |
| Lean (bet the side BTC is on now) | 1582 | 75.2% | 74.8% | +0.003 | -0.017 to +0.023 | $+49.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1024 | 33.6% | 30.4% | +0.032 | +0.008 to +0.056 | $+327.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 91 | 85.7% | 71.7% | +0.140 | +0.067 to +0.213 | $+127.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1669 vs market 0.1693 -> **model is sharper**

## 2:00 left (1596 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1492 | 60.4% | 58.5% | +0.019 | +0.001 to +0.037 | $+280.42 | PASSES |
| Lean (bet the side BTC is on now) | 1459 | 81.6% | 80.0% | +0.016 | -0.003 to +0.035 | $+232.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1199 | 22.2% | 20.6% | +0.016 | -0.003 to +0.035 | $+191.93 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 46 | 87.0% | 72.9% | +0.141 | +0.042 to +0.239 | $+64.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1288 -> **market is sharper**

## 1:00 left (1572 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1169 | 48.7% | 46.4% | +0.023 | +0.005 to +0.041 | $+270.40 | PASSES |
| Lean (bet the side BTC is on now) | 967 | 84.5% | 81.1% | +0.034 | +0.012 to +0.055 | $+326.80 | PASSES |
| Edge (model beats the ask by 3c+) | 1395 | 14.0% | 11.5% | +0.025 | +0.012 to +0.039 | $+351.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0895 vs market 0.0930 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1658, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1657, bias $-6.00, sd $22.19 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1866 | 947 | 55% | 55% |
| 60%-70% | 1724 | 1018 | 65% | 69% |
| 70%-80% | 1449 | 955 | 75% | 80% |
| 80%-90% | 2831 | 1218 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1610 | 7701 | 0.1581 | 0.1603 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1658 (1610 with decision logging, v16+)
- Markets with a signal: 622
- Alerts attempted: 283 · delivered: 277 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 183 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 245 markets, would have won 161, +138.49 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 131 markets, would have won 101, +312.13 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 15 markets, would have won 11, +18.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 246/277 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1658 · valid comparisons: 1568
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 54 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.17, typical gap $5.18, worst $23.86
- Coinbase would have named the wrong winner: 60/1568 (3.8%)
- Rounds settling within $10 of the target: 215, wrong winner 56 (26%)
- Rounds settling within $25 of the target: 548, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 922, wrong winner 60 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 277 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 183
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 283
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 142/277 | 135 | 0 | -48.88 |
| 10s | 136/277 | 141 | 0 | -54.92 |
| 20s | 122/277 | 155 | 0 | -49.39 |
| 30s | 94/277 | 183 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 151 · loops: 249089 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
