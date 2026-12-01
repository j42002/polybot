---
polybot_auto: true
updated: 2026-12-01 05:20 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-01 04:43 UTC | 7798 checkpoints logged | 7526 graded | 1586 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1538 settled rounds observed · 272 alerts (267 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 59/1501 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 81
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1597 on 1538 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 134/267 · 10s 129/267 · 20s 116/267 · 30s 89/267
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 144 runs, stalls over 5s 19/237545 loops, longest BTC price gap 21.8s · checks with no market quote 176/7526 (book fallback used 3075) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 155/267 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 45, of which right 27/45. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1466 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1463 | 67.8% | 65.3% | +0.025 | +0.001 to +0.048 | $+361.51 | PASSES |
| Lean (bet the side BTC is on now) | 1466 | 67.5% | 67.4% | +0.002 | -0.022 to +0.025 | $+23.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 805 | 48.1% | 41.6% | +0.065 | +0.034 to +0.096 | $+520.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 376 | 63.8% | 51.7% | +0.121 | +0.072 to +0.169 | $+454.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2100 -> **model is sharper**

## 3:30 left (1515 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1507 | 65.4% | 64.2% | +0.012 | -0.010 to +0.034 | $+180.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 1513 | 71.2% | 71.6% | -0.004 | -0.026 to +0.018 | $-60.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 900 | 38.2% | 35.2% | +0.030 | +0.002 to +0.058 | $+272.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 174 | 54.6% | 51.0% | +0.036 | -0.037 to +0.108 | $+61.89 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1873 vs market 0.1881 -> **model is sharper**

## 3:00 left (1520 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1508 | 66.1% | 62.9% | +0.032 | +0.012 to +0.053 | $+485.05 | PASSES |
| Lean (bet the side BTC is on now) | 1510 | 75.2% | 74.7% | +0.005 | -0.016 to +0.025 | $+70.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 978 | 33.7% | 30.7% | +0.031 | +0.006 to +0.055 | $+298.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 87 | 85.1% | 71.8% | +0.132 | +0.056 to +0.208 | $+115.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1673 vs market 0.1694 -> **model is sharper**

## 2:00 left (1524 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1430 | 60.3% | 58.4% | +0.020 | +0.001 to +0.039 | $+284.75 | PASSES |
| Lean (bet the side BTC is on now) | 1399 | 81.6% | 79.9% | +0.017 | -0.002 to +0.036 | $+240.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1147 | 22.2% | 20.7% | +0.015 | -0.004 to +0.034 | $+170.61 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1284 -> **market is sharper**

## 1:00 left (1501 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1122 | 48.8% | 46.6% | +0.021 | +0.003 to +0.039 | $+239.62 | PASSES |
| Lean (bet the side BTC is on now) | 929 | 84.6% | 81.2% | +0.034 | +0.013 to +0.056 | $+319.92 | PASSES |
| Edge (model beats the ask by 3c+) | 1335 | 13.9% | 11.6% | +0.023 | +0.009 to +0.037 | $+308.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0892 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1586, bias $-0.02, sd $0.41 (set BASIS_SD near 0)
- spot at open: n=1585, bias $-6.16, sd $22.42 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1788 | 905 | 55% | 56% |
| 60%-70% | 1649 | 976 | 65% | 69% |
| 70%-80% | 1390 | 912 | 75% | 80% |
| 80%-90% | 2688 | 1158 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1538 | 7346 | 0.1579 | 0.1597 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1586 (1538 with decision logging, v16+)
- Markets with a signal: 604
- Alerts attempted: 272 · delivered: 267 · delivery failed: 5
- Simulated fills (quote available, size not verified): 89
- Expired alerts: 178 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 239 markets, would have won 156, +126.49 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 129 markets, would have won 99, +304.20 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 238/267 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1582 · valid comparisons: 1501
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 48 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.28, typical gap $5.23, worst $23.86
- Coinbase would have named the wrong winner: 59/1501 (3.9%)
- Rounds settling within $10 of the target: 207, wrong winner 55 (27%)
- Rounds settling within $25 of the target: 527, wrong winner 59 (11%)
- Rounds settling within $50 of the target: 884, wrong winner 59 (7%)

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

- Runs: 144 · loops: 237545 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
