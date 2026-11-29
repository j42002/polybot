---
polybot_auto: true
updated: 2026-11-29 20:52 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 20:26 UTC | 5968 checkpoints logged | 5749 graded | 1208 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1160 settled rounds observed · 207 alerts (202 delivered) · **65 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 45/1132 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1620 on 1160 rounds -> model sharper
3. **Simulated profit after fees:** -12.66 on 65 trades of $10 · win rate 46% vs break-even 48%, 95% range per trade -3.10 to +2.71
4. **Quote available at simulated tap (size not verified):** 5s 91/202 · 10s 89/202 · 20s 81/202 · 30s 65/202
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 109 runs, stalls over 5s 19/179797 loops, longest BTC price gap 21.8s · checks with no market quote 121/5696 (book fallback used 2291) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 65/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 65/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 120/202 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 65 tickets at every delay (right 30/65): 5s -41.40 · 10s -43.45 · 20s -32.35 · 30s -12.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 26, of which right 18/26. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1128 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1125 | 67.6% | 65.0% | +0.027 | -0.000 to +0.053 | $+298.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 1128 | 67.4% | 67.0% | +0.004 | -0.023 to +0.030 | $+39.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 597 | 49.9% | 42.7% | +0.072 | +0.036 to +0.108 | $+431.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 293 | 63.8% | 51.5% | +0.123 | +0.068 to +0.178 | $+360.32 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2058 vs market 0.2123 -> **model is sharper**

## 3:30 left (1153 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1147 | 65.5% | 63.6% | +0.019 | -0.006 to +0.044 | $+217.18 | NO EDGE |
| Lean (bet the side BTC is on now) | 1152 | 70.9% | 71.2% | -0.003 | -0.028 to +0.022 | $-35.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 666 | 38.6% | 36.0% | +0.026 | -0.007 to +0.059 | $+172.93 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 134 | 55.2% | 51.6% | +0.037 | -0.047 to +0.120 | $+48.94 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1900 vs market 0.1906 -> **model is sharper**

## 3:00 left (1160 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1154 | 65.5% | 63.0% | +0.025 | +0.001 to +0.049 | $+289.78 | PASSES |
| Lean (bet the side BTC is on now) | 1155 | 75.1% | 74.5% | +0.006 | -0.018 to +0.030 | $+65.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 728 | 34.2% | 31.0% | +0.032 | +0.003 to +0.061 | $+232.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1692 vs market 0.1716 -> **model is sharper**

## 2:00 left (1162 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1101 | 60.2% | 58.3% | +0.019 | -0.002 to +0.041 | $+212.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 1079 | 81.6% | 80.0% | +0.016 | -0.006 to +0.038 | $+171.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 866 | 22.6% | 20.8% | +0.018 | -0.005 to +0.040 | $+155.08 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 33 | 87.9% | 74.1% | +0.137 | +0.025 to +0.249 | $+45.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1314 vs market 0.1302 -> **market is sharper**

## 1:00 left (1146 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 861 | 49.0% | 47.4% | +0.016 | -0.005 to +0.037 | $+137.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 724 | 84.7% | 81.2% | +0.035 | +0.010 to +0.060 | $+253.55 | PASSES |
| Edge (model beats the ask by 3c+) | 1010 | 14.5% | 11.6% | +0.029 | +0.013 to +0.045 | $+293.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0898 vs market 0.0954 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1208, bias $-0.03, sd $0.47 (set BASIS_SD near 0)
- spot at open: n=1207, bias $-5.22, sd $20.79 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1396 | 705 | 55% | 56% |
| 60%-70% | 1270 | 757 | 65% | 70% |
| 70%-80% | 1066 | 696 | 75% | 79% |
| 80%-90% | 2006 | 866 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1160 | 5569 | 0.1596 | 0.162 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1208 (1160 with decision logging, v16+)
- Markets with a signal: 462
- Alerts attempted: 207 · delivered: 202 · delivery failed: 5
- Simulated fills (quote available, size not verified): 65
- Expired alerts: 137 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 183 markets, would have won 118, +78.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 99 markets, would have won 73, +212.82 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 183/202 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1198 · valid comparisons: 1132
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 39 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.19, typical gap $4.61, worst $21.03
- Coinbase would have named the wrong winner: 45/1132 (4.0%)
- Rounds settling within $10 of the target: 177, wrong winner 44 (25%)
- Rounds settling within $25 of the target: 440, wrong winner 45 (10%)
- Rounds settling within $50 of the target: 712, wrong winner 45 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 202 (goal: 300)
- Simulated paper trades: 65 · no-trade (expired/unconfirmed): 137
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 30/65 = 46% vs break-even 47.5% (price paid + fee)
- Paper P&L after fees: -12.66 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 207
- Coinbase trade -> we received it: median 994 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 91/202 | 111 | 0 | +65.40 |
| 10s | 89/202 | 113 | 0 | +36.15 |
| 20s | 81/202 | 121 | 0 | +45.09 |
| 30s | 65/202 | 137 | 0 | -12.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 109 · loops: 179797 · loops over 5s: 19 (0.01%)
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
