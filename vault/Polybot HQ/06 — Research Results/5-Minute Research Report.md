---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 09:21 UTC | 6697 checkpoints logged | 6440 graded | 1359 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1311 settled rounds observed · 237 alerts (232 delivered) · **79 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 54/1279 valid rounds (4.2%) where Coinbase points at the wrong winner · missing 73
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1600 on 1311 rounds -> model sharper
3. **Simulated profit after fees:** -86.38 on 79 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -3.66 to +1.47
4. **Quote available at simulated tap (size not verified):** 5s 112/232 · 10s 109/232 · 20s 99/232 · 30s 79/232
5. **Max drawdown:** -137.78
6. **Loop health and missing data:** 123 runs, stalls over 5s 19/202897 loops, longest BTC price gap 21.8s · checks with no market quote 158/6425 (book fallback used 2590) · bad close samples 30 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 79/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 79/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 136/232 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 79 tickets at every delay (right 34/79): 5s -110.92 · 10s -112.97 · 20s -101.85 · 30s -86.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 33, of which right 23/33. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1259 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1256 | 68.0% | 64.9% | +0.031 | +0.005 to +0.056 | $+386.13 | PASSES |
| Lean (bet the side BTC is on now) | 1259 | 67.3% | 67.0% | +0.003 | -0.023 to +0.028 | $+34.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 681 | 50.1% | 42.6% | +0.075 | +0.041 to +0.109 | $+509.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 333 | 64.9% | 51.7% | +0.131 | +0.080 to +0.183 | $+437.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2117 -> **model is sharper**

## 3:30 left (1289 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1281 | 65.3% | 63.8% | +0.015 | -0.009 to +0.039 | $+191.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 1287 | 71.1% | 71.2% | -0.001 | -0.025 to +0.023 | $-16.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 755 | 38.9% | 36.2% | +0.028 | -0.003 to +0.058 | $+207.87 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 154 | 54.5% | 51.2% | +0.033 | -0.044 to +0.111 | $+51.48 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1886 vs market 0.1894 -> **model is sharper**

## 3:00 left (1297 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1288 | 66.3% | 62.9% | +0.034 | +0.012 to +0.056 | $+439.06 | PASSES |
| Lean (bet the side BTC is on now) | 1290 | 75.2% | 74.5% | +0.007 | -0.015 to +0.029 | $+89.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 828 | 34.4% | 31.2% | +0.032 | +0.005 to +0.059 | $+263.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 75 | 84.0% | 72.2% | +0.118 | +0.035 to +0.202 | $+88.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1673 vs market 0.1698 -> **model is sharper**

## 2:00 left (1307 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1235 | 59.9% | 58.1% | +0.018 | -0.002 to +0.038 | $+221.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 1207 | 81.9% | 79.9% | +0.020 | -0.000 to +0.041 | $+242.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 968 | 22.4% | 21.0% | +0.014 | -0.007 to +0.035 | $+137.60 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 41 | 85.4% | 73.5% | +0.119 | +0.011 to +0.227 | $+48.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1280 -> **market is sharper**

## 1:00 left (1288 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 971 | 48.6% | 47.0% | +0.016 | -0.004 to +0.035 | $+152.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 809 | 84.8% | 81.3% | +0.035 | +0.011 to +0.058 | $+280.81 | PASSES |
| Edge (model beats the ask by 3c+) | 1137 | 13.8% | 11.4% | +0.024 | +0.009 to +0.039 | $+271.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1359, bias $-0.03, sd $0.44 (set BASIS_SD near 0)
- spot at open: n=1358, bias $-5.80, sd $21.27 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1545 | 783 | 55% | 56% |
| 60%-70% | 1406 | 841 | 65% | 70% |
| 70%-80% | 1194 | 785 | 75% | 79% |
| 80%-90% | 2284 | 980 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1311 | 6260 | 0.1579 | 0.16 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1359 (1311 with decision logging, v16+)
- Markets with a signal: 531
- Alerts attempted: 237 · delivered: 232 · delivery failed: 5
- Simulated fills (quote available, size not verified): 79
- Expired alerts: 153 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 214 markets, would have won 143, +136.72 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 113 markets, would have won 84, +249.19 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 209/232 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1352 · valid comparisons: 1279
- Missing/untrusted: 30 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.00, typical gap $5.16, worst $23.86
- Coinbase would have named the wrong winner: 54/1279 (4.2%)
- Rounds settling within $10 of the target: 189, wrong winner 51 (27%)
- Rounds settling within $25 of the target: 476, wrong winner 54 (11%)
- Rounds settling within $50 of the target: 787, wrong winner 54 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 232 (goal: 300)
- Simulated paper trades: 79 · no-trade (expired/unconfirmed): 153
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 34/79 = 43% vs break-even 46.2% (price paid + fee)
- Paper P&L after fees: -86.38 at $10 a trade · max drawdown: -137.78

## Ticket speed (measured, not assumed)

- Tickets: 237
- Coinbase trade -> we received it: median 1023 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 112/232 | 120 | 0 | +7.56 |
| 10s | 109/232 | 123 | 0 | -30.11 |
| 20s | 99/232 | 133 | 0 | -0.33 |
| 30s | 79/232 | 153 | 0 | -86.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 123 · loops: 202897 · loops over 5s: 19 (0.01%)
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
