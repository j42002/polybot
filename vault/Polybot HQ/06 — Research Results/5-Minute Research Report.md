---
polybot_auto: true
updated: 2026-11-30 14:25 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 13:58 UTC | 6964 checkpoints logged | 6705 graded | 1415 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1367 settled rounds observed · 250 alerts (245 delivered) · **85 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 55/1335 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 72
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1599 on 1367 rounds -> model sharper
3. **Simulated profit after fees:** -91.90 on 85 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.53 to +1.37
4. **Quote available at simulated tap (size not verified):** 5s 121/245 · 10s 118/245 · 20s 107/245 · 30s 85/245
5. **Max drawdown:** -140.03
6. **Loop health and missing data:** 128 runs, stalls over 5s 19/211146 loops, longest BTC price gap 21.8s · checks with no market quote 163/6692 (book fallback used 2720) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 85/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 85/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 144/245 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 85 tickets at every delay (right 37/85): 5s -115.01 · 10s -117.02 · 20s -105.90 · 30s -91.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 36, of which right 24/36. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1310 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1307 | 67.9% | 65.0% | +0.029 | +0.004 to +0.054 | $+380.18 | PASSES |
| Lean (bet the side BTC is on now) | 1310 | 67.5% | 67.0% | +0.004 | -0.020 to +0.029 | $+56.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 715 | 49.9% | 42.6% | +0.073 | +0.040 to +0.106 | $+521.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 350 | 64.3% | 51.9% | +0.124 | +0.074 to +0.174 | $+434.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2107 -> **model is sharper**

## 3:30 left (1345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1337 | 65.2% | 63.9% | +0.013 | -0.010 to +0.037 | $+179.78 | NO EDGE |
| Lean (bet the side BTC is on now) | 1343 | 71.1% | 71.3% | -0.002 | -0.025 to +0.022 | $-20.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 789 | 39.0% | 36.1% | +0.029 | -0.001 to +0.059 | $+228.15 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 157 | 54.1% | 51.2% | +0.030 | -0.047 to +0.106 | $+46.59 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1879 vs market 0.1888 -> **model is sharper**

## 3:00 left (1352 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1342 | 66.0% | 62.8% | +0.032 | +0.011 to +0.054 | $+436.08 | PASSES |
| Lean (bet the side BTC is on now) | 1344 | 75.1% | 74.4% | +0.006 | -0.016 to +0.028 | $+86.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 866 | 34.8% | 31.4% | +0.034 | +0.007 to +0.060 | $+293.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 80 | 85.0% | 72.0% | +0.130 | +0.051 to +0.209 | $+104.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1669 vs market 0.1696 -> **model is sharper**

## 2:00 left (1359 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1277 | 60.1% | 58.2% | +0.019 | -0.001 to +0.038 | $+237.46 | NO EDGE |
| Lean (bet the side BTC is on now) | 1249 | 82.0% | 79.8% | +0.022 | +0.002 to +0.042 | $+273.88 | PASSES |
| Edge (model beats the ask by 3c+) | 1011 | 22.7% | 21.1% | +0.016 | -0.005 to +0.036 | $+158.21 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1280 -> **market is sharper**

## 1:00 left (1339 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1008 | 48.9% | 47.3% | +0.016 | -0.003 to +0.035 | $+161.96 | NO EDGE |
| Lean (bet the side BTC is on now) | 839 | 84.9% | 81.2% | +0.036 | +0.013 to +0.059 | $+304.44 | PASSES |
| Edge (model beats the ask by 3c+) | 1185 | 14.0% | 11.5% | +0.025 | +0.010 to +0.040 | $+299.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0883 vs market 0.0923 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1415, bias $-0.03, sd $0.43 (set BASIS_SD near 0)
- spot at open: n=1414, bias $-6.26, sd $21.20 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1613 | 816 | 55% | 56% |
| 60%-70% | 1460 | 873 | 65% | 69% |
| 70%-80% | 1240 | 814 | 75% | 80% |
| 80%-90% | 2381 | 1021 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1367 | 6525 | 0.1575 | 0.1599 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1415 (1367 with decision logging, v16+)
- Markets with a signal: 555
- Alerts attempted: 250 · delivered: 245 · delivery failed: 5
- Simulated fills (quote available, size not verified): 85
- Expired alerts: 160 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 222 markets, would have won 146, +120.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 117 markets, would have won 88, +265.01 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 220/245 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1407 · valid comparisons: 1335
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 42 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.29, typical gap $5.28, worst $23.86
- Coinbase would have named the wrong winner: 55/1335 (4.1%)
- Rounds settling within $10 of the target: 194, wrong winner 52 (27%)
- Rounds settling within $25 of the target: 492, wrong winner 55 (11%)
- Rounds settling within $50 of the target: 818, wrong winner 55 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 245 (goal: 300)
- Simulated paper trades: 85 · no-trade (expired/unconfirmed): 160
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 37/85 = 44% vs break-even 46.4% (price paid + fee)
- Paper P&L after fees: -91.90 at $10 a trade · max drawdown: -140.03

## Ticket speed (measured, not assumed)

- Tickets: 250
- Coinbase trade -> we received it: median 1044 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1546 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 121/245 | 124 | 0 | -6.81 |
| 10s | 118/245 | 127 | 0 | -44.44 |
| 20s | 107/245 | 138 | 0 | -25.43 |
| 30s | 85/245 | 160 | 0 | -91.90 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 128 · loops: 211146 · loops over 5s: 19 (0.01%)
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
