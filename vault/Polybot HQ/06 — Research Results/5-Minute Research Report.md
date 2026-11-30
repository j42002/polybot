---
polybot_auto: true
updated: 2026-11-30 23:12 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 23:11 UTC | 7477 checkpoints logged | 7206 graded | 1519 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1471 settled rounds observed · 267 alerts (262 delivered) · **89 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 58/1434 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 82
2. **Model vs market accuracy (Brier, lower is better):** model 0.1582 vs market 0.1604 on 1471 rounds -> model sharper
3. **Simulated profit after fees:** -109.40 on 89 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.62 to +1.16
4. **Quote available at simulated tap (size not verified):** 5s 133/262 · 10s 129/262 · 20s 116/262 · 30s 89/262
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 138 runs, stalls over 5s 19/227645 loops, longest BTC price gap 21.8s · checks with no market quote 172/7205 (book fallback used 2938) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 89/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 89/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 152/262 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 89 tickets at every delay (right 38/89): 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 44, of which right 27/44. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1403 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1400 | 67.6% | 65.2% | +0.024 | +0.001 to +0.048 | $+342.75 | PASSES |
| Lean (bet the side BTC is on now) | 1403 | 67.4% | 67.2% | +0.001 | -0.023 to +0.025 | $+19.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 770 | 48.3% | 41.9% | +0.064 | +0.032 to +0.095 | $+491.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 364 | 63.5% | 51.8% | +0.117 | +0.068 to +0.166 | $+426.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2105 -> **model is sharper**

## 3:30 left (1448 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1440 | 65.5% | 64.1% | +0.014 | -0.008 to +0.036 | $+202.96 | NO EDGE |
| Lean (bet the side BTC is on now) | 1446 | 71.0% | 71.4% | -0.004 | -0.026 to +0.019 | $-51.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 854 | 38.8% | 35.7% | +0.031 | +0.002 to +0.060 | $+262.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 170 | 55.3% | 51.1% | +0.042 | -0.031 to +0.115 | $+70.62 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1880 vs market 0.1891 -> **model is sharper**

## 3:00 left (1454 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1443 | 66.1% | 63.0% | +0.031 | +0.010 to +0.052 | $+445.83 | PASSES |
| Lean (bet the side BTC is on now) | 1445 | 74.9% | 74.6% | +0.004 | -0.017 to +0.025 | $+54.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 935 | 34.0% | 30.9% | +0.031 | +0.005 to +0.056 | $+288.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 83 | 85.5% | 71.9% | +0.136 | +0.060 to +0.213 | $+113.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1679 vs market 0.1700 -> **model is sharper**

## 2:00 left (1461 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1374 | 60.6% | 58.4% | +0.022 | +0.003 to +0.041 | $+299.45 | PASSES |
| Lean (bet the side BTC is on now) | 1344 | 81.8% | 80.0% | +0.019 | -0.001 to +0.038 | $+252.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1093 | 22.4% | 20.8% | +0.016 | -0.004 to +0.035 | $+172.93 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 43 | 86.0% | 73.1% | +0.129 | +0.025 to +0.233 | $+55.60 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1281 -> **market is sharper**

## 1:00 left (1440 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1076 | 48.5% | 46.5% | +0.020 | +0.001 to +0.039 | $+216.93 | PASSES |
| Lean (bet the side BTC is on now) | 890 | 84.3% | 81.1% | +0.032 | +0.009 to +0.055 | $+285.64 | PASSES |
| Edge (model beats the ask by 3c+) | 1279 | 13.8% | 11.4% | +0.025 | +0.010 to +0.039 | $+315.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0905 vs market 0.0937 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1519, bias $-0.02, sd $0.42 (set BASIS_SD near 0)
- spot at open: n=1518, bias $-6.59, sd $22.31 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1714 | 869 | 55% | 56% |
| 60%-70% | 1583 | 937 | 65% | 69% |
| 70%-80% | 1331 | 879 | 75% | 80% |
| 80%-90% | 2567 | 1104 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1471 | 7026 | 0.1582 | 0.1604 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1519 (1471 with decision logging, v16+)
- Markets with a signal: 584
- Alerts attempted: 267 · delivered: 262 · delivery failed: 5
- Simulated fills (quote available, size not verified): 89
- Expired alerts: 173 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 229 markets, would have won 150, +120.53 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 123 markets, would have won 94, +291.42 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 235/262 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1516 · valid comparisons: 1434
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 49 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.47, typical gap $5.22, worst $23.86
- Coinbase would have named the wrong winner: 58/1434 (4.0%)
- Rounds settling within $10 of the target: 204, wrong winner 54 (26%)
- Rounds settling within $25 of the target: 514, wrong winner 58 (11%)
- Rounds settling within $50 of the target: 853, wrong winner 58 (7%)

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

- Runs: 138 · loops: 227645 · loops over 5s: 19 (0.01%)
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
