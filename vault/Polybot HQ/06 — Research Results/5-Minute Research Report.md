---
polybot_auto: true
updated: 2026-12-01 00:07 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-01 00:07 UTC | 7530 checkpoints logged | 7257 graded | 1530 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1482 settled rounds observed · 267 alerts (262 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 58/1445 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 82
2. **Model vs market accuracy (Brier, lower is better):** model 0.1581 vs market 0.1601 on 1482 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 133/262 · 10s 129/262 · 20s 116/262 · 30s 89/262
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 139 runs, stalls over 5s 19/229295 loops, longest BTC price gap 21.8s · checks with no market quote 173/7258 (book fallback used 2954) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 152/262 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 44, of which right 27/44. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1413 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1410 | 67.7% | 65.2% | +0.025 | +0.001 to +0.048 | $+346.11 | PASSES |
| Lean (bet the side BTC is on now) | 1413 | 67.4% | 67.2% | +0.002 | -0.022 to +0.026 | $+29.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 778 | 48.1% | 41.9% | +0.062 | +0.031 to +0.094 | $+482.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 366 | 63.4% | 51.8% | +0.116 | +0.067 to +0.165 | $+424.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2102 -> **model is sharper**

## 3:30 left (1459 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1451 | 65.5% | 64.1% | +0.014 | -0.008 to +0.037 | $+209.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 1457 | 71.1% | 71.4% | -0.003 | -0.025 to +0.019 | $-42.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 862 | 38.6% | 35.7% | +0.030 | +0.001 to +0.058 | $+256.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 171 | 55.6% | 51.1% | +0.044 | -0.028 to +0.117 | $+75.99 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1877 vs market 0.1887 -> **model is sharper**

## 3:00 left (1464 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1453 | 66.1% | 63.0% | +0.032 | +0.011 to +0.052 | $+457.73 | PASSES |
| Lean (bet the side BTC is on now) | 1455 | 75.1% | 74.6% | +0.004 | -0.017 to +0.025 | $+62.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 943 | 33.8% | 30.8% | +0.030 | +0.005 to +0.055 | $+282.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 83 | 85.5% | 71.9% | +0.136 | +0.060 to +0.213 | $+113.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1675 vs market 0.1696 -> **model is sharper**

## 2:00 left (1471 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1383 | 60.6% | 58.5% | +0.021 | +0.002 to +0.040 | $+287.34 | PASSES |
| Lean (bet the side BTC is on now) | 1353 | 81.7% | 79.9% | +0.018 | -0.001 to +0.037 | $+244.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1103 | 22.3% | 20.9% | +0.014 | -0.005 to +0.034 | $+157.28 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 44 | 86.4% | 73.0% | +0.134 | +0.032 to +0.236 | $+58.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1292 vs market 0.1278 -> **market is sharper**

## 1:00 left (1450 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1084 | 48.5% | 46.5% | +0.021 | +0.002 to +0.039 | $+222.53 | PASSES |
| Lean (bet the side BTC is on now) | 897 | 84.3% | 81.0% | +0.033 | +0.010 to +0.055 | $+291.88 | PASSES |
| Edge (model beats the ask by 3c+) | 1288 | 13.8% | 11.4% | +0.024 | +0.010 to +0.039 | $+313.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0903 vs market 0.0934 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1530, bias $-0.02, sd $0.42 (set BASIS_SD near 0)
- spot at open: n=1529, bias $-6.48, sd $22.29 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1725 | 876 | 55% | 56% |
| 60%-70% | 1592 | 944 | 65% | 69% |
| 70%-80% | 1345 | 886 | 75% | 80% |
| 80%-90% | 2584 | 1113 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1482 | 7077 | 0.1581 | 0.1601 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1530 (1482 with decision logging, v16+)
- Markets with a signal: 588
- Alerts attempted: 267 · delivered: 262 · delivery failed: 5
- Simulated fills (quote available, size not verified): 89
- Expired alerts: 173 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 230 markets, would have won 151, +125.09 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 126 markets, would have won 96, +294.14 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 235/262 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1527 · valid comparisons: 1445
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 49 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.42, typical gap $5.24, worst $23.86
- Coinbase would have named the wrong winner: 58/1445 (4.0%)
- Rounds settling within $10 of the target: 204, wrong winner 54 (26%)
- Rounds settling within $25 of the target: 517, wrong winner 58 (11%)
- Rounds settling within $50 of the target: 859, wrong winner 58 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 262 (goal: 300)
- Simulated paper trades: 89 · no-trade (expired/unconfirmed): 173
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/89 = 43% vs break-even 46.0% (price paid + fee)
- Paper P&L after fees: -109.40 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 267
- Coinbase trade -> we received it: median 1027 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 133/262 | 129 | 0 | -49.00 |
| 10s | 129/262 | 133 | 0 | -76.05 |
| 20s | 116/262 | 146 | 0 | -55.65 |
| 30s | 89/262 | 173 | 0 | -109.40 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 139 · loops: 229295 · loops over 5s: 19 (0.01%)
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
