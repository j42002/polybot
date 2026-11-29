---
polybot_auto: true
updated: 2026-11-29 22:57 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 22:17 UTC | 6071 checkpoints logged | 5849 graded | 1230 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1182 settled rounds observed · 211 alerts (206 delivered) · **67 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 46/1154 valid rounds (4.0%) where Coinbase points at the wrong winner · missing 66
2. **Model vs market accuracy (Brier, lower is better):** model 0.1596 vs market 0.1624 on 1182 rounds -> model sharper
3. **Simulated profit after fees:** -6.67 on 67 trades of $10 · win rate 46% vs break-even 48%, 95% range per trade -2.97 to +2.77
4. **Quote available at simulated tap (size not verified):** 5s 95/206 · 10s 93/206 · 20s 84/206 · 30s 67/206
5. **Max drawdown:** -75.85
6. **Loop health and missing data:** 111 runs, stalls over 5s 19/183097 loops, longest BTC price gap 21.8s · checks with no market quote 123/5799 (book fallback used 2344) · bad close samples 27 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 67/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 67/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 122/205 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 67 tickets at every delay (right 31/67): 5s -35.43 · 10s -37.48 · 20s -26.36 · 30s -6.67. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 27, of which right 19/27. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1149 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1146 | 67.6% | 64.9% | +0.027 | +0.000 to +0.053 | $+307.70 | PASSES |
| Lean (bet the side BTC is on now) | 1149 | 67.3% | 67.0% | +0.003 | -0.024 to +0.029 | $+29.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 608 | 49.8% | 42.5% | +0.073 | +0.037 to +0.109 | $+444.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 298 | 63.8% | 51.4% | +0.124 | +0.069 to +0.179 | $+369.70 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2057 vs market 0.2123 -> **model is sharper**

## 3:30 left (1172 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1165 | 65.2% | 63.5% | +0.017 | -0.008 to +0.042 | $+203.20 | NO EDGE |
| Lean (bet the side BTC is on now) | 1170 | 70.8% | 71.2% | -0.004 | -0.029 to +0.021 | $-47.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 679 | 38.9% | 36.0% | +0.029 | -0.004 to +0.062 | $+196.52 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 137 | 55.5% | 51.6% | +0.038 | -0.044 to +0.121 | $+52.63 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1901 vs market 0.1916 -> **model is sharper**

## 3:00 left (1180 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1173 | 65.6% | 62.9% | +0.027 | +0.004 to +0.051 | $+317.58 | PASSES |
| Lean (bet the side BTC is on now) | 1174 | 75.0% | 74.4% | +0.006 | -0.018 to +0.030 | $+70.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 743 | 34.5% | 31.0% | +0.035 | +0.006 to +0.064 | $+257.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 83.3% | 71.8% | +0.116 | +0.025 to +0.206 | $+76.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1688 vs market 0.1718 -> **model is sharper**

## 2:00 left (1182 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1119 | 60.0% | 58.3% | +0.017 | -0.004 to +0.038 | $+189.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 1097 | 81.5% | 79.9% | +0.016 | -0.006 to +0.037 | $+173.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 878 | 22.6% | 20.9% | +0.017 | -0.006 to +0.039 | $+145.84 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 34 | 85.3% | 73.8% | +0.115 | -0.002 to +0.232 | $+39.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1317 vs market 0.1302 -> **market is sharper**

## 1:00 left (1166 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 880 | 48.8% | 47.2% | +0.015 | -0.006 to +0.036 | $+134.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 739 | 84.4% | 81.0% | +0.035 | +0.010 to +0.060 | $+257.38 | PASSES |
| Edge (model beats the ask by 3c+) | 1027 | 14.6% | 11.6% | +0.030 | +0.014 to +0.046 | $+306.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0902 vs market 0.0962 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1230, bias $-0.03, sd $0.47 (set BASIS_SD near 0)
- spot at open: n=1229, bias $-5.29, sd $20.79 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1430 | 719 | 55% | 56% |
| 60%-70% | 1293 | 770 | 65% | 69% |
| 70%-80% | 1079 | 707 | 75% | 79% |
| 80%-90% | 2036 | 877 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1182 | 5669 | 0.1596 | 0.1624 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1230 (1182 with decision logging, v16+)
- Markets with a signal: 470
- Alerts attempted: 211 · delivered: 206 · delivery failed: 5
- Simulated fills (quote available, size not verified): 67
- Expired alerts: 139 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 187 markets, would have won 121, +86.63 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 102 markets, would have won 75, +219.53 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 12 markets, would have won 9, +17.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 187/206 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1220 · valid comparisons: 1154
- Missing/untrusted: 27 sampling gaps (>6s hole or <20 samples), 39 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.37, typical gap $4.84, worst $23.86
- Coinbase would have named the wrong winner: 46/1154 (4.0%)
- Rounds settling within $10 of the target: 180, wrong winner 45 (25%)
- Rounds settling within $25 of the target: 447, wrong winner 46 (10%)
- Rounds settling within $50 of the target: 725, wrong winner 46 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 205 (goal: 300)
- Simulated paper trades: 67 · no-trade (expired/unconfirmed): 138
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 31/67 = 46% vs break-even 47.5% (price paid + fee)
- Paper P&L after fees: -6.67 at $10 a trade · max drawdown: -75.85

## Ticket speed (measured, not assumed)

- Tickets: 211
- Coinbase trade -> we received it: median 992 ms (worst 9865)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 94/205 | 111 | 0 | +77.66 |
| 10s | 92/205 | 113 | 0 | +48.41 |
| 20s | 84/205 | 121 | 0 | +57.37 |
| 30s | 67/205 | 138 | 0 | -6.67 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 111 · loops: 183097 · loops over 5s: 19 (0.01%)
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
