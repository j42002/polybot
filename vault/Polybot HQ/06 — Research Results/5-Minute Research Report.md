---
polybot_auto: true
updated: 2026-11-29 16:39 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 15:49 UTC | 5714 checkpoints logged | 5501 graded | 1157 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1109 settled rounds observed · 200 alerts (195 delivered) · **62 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 42/1084 valid rounds (3.9%) where Coinbase points at the wrong winner · missing 59
2. **Model vs market accuracy (Brier, lower is better):** model 0.1585 vs market 0.1607 on 1109 rounds -> model sharper
3. **Simulated profit after fees:** -6.90 on 62 trades of $10 · win rate 47% vs break-even 47%, 95% range per trade -3.08 to +2.86
4. **Quote available at simulated tap (size not verified):** 5s 85/195 · 10s 83/195 · 20s 76/195 · 30s 62/195
5. **Max drawdown:** -74.45
6. **Loop health and missing data:** 104 runs, stalls over 5s 19/171547 loops, longest BTC price gap 21.8s · checks with no market quote 116/5442 (book fallback used 2201) · bad close samples 25 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 62/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 62/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 117/195 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 62 tickets at every delay (right 29/62): 5s -37.00 · 10s -39.16 · 20s -26.69 · 30s -6.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 23, of which right 17/23. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1083 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1080 | 67.8% | 65.0% | +0.028 | +0.001 to +0.055 | $+304.62 | PASSES |
| Lean (bet the side BTC is on now) | 1083 | 67.8% | 67.0% | +0.008 | -0.019 to +0.036 | $+89.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 578 | 50.2% | 42.9% | +0.073 | +0.036 to +0.110 | $+422.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 283 | 63.6% | 51.6% | +0.120 | +0.063 to +0.176 | $+338.37 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2052 vs market 0.2118 -> **model is sharper**

## 3:30 left (1103 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1097 | 65.8% | 63.4% | +0.024 | -0.002 to +0.049 | $+260.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 1102 | 71.1% | 71.1% | +0.000 | -0.026 to +0.026 | $+2.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 635 | 38.7% | 36.0% | +0.027 | -0.006 to +0.061 | $+174.01 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 130 | 56.2% | 51.5% | +0.046 | -0.038 to +0.130 | $+60.27 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1899 vs market 0.1906 -> **model is sharper**

## 3:00 left (1109 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1104 | 65.5% | 62.8% | +0.026 | +0.002 to +0.051 | $+291.57 | PASSES |
| Lean (bet the side BTC is on now) | 1105 | 75.3% | 74.4% | +0.009 | -0.015 to +0.034 | $+103.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 697 | 34.0% | 31.2% | +0.028 | -0.002 to +0.057 | $+191.93 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 82.8% | 71.8% | +0.110 | +0.017 to +0.204 | $+70.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1683 vs market 0.1699 -> **model is sharper**

## 2:00 left (1111 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1054 | 60.4% | 58.6% | +0.018 | -0.003 to +0.040 | $+193.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 1034 | 81.9% | 80.0% | +0.019 | -0.003 to +0.041 | $+198.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 826 | 22.6% | 20.8% | +0.018 | -0.004 to +0.041 | $+151.26 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 32 | 90.6% | 74.2% | +0.164 | +0.062 to +0.266 | $+52.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1277 -> **market is sharper**

## 1:00 left (1095 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 829 | 48.4% | 47.3% | +0.011 | -0.010 to +0.032 | $+91.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 697 | 85.1% | 81.3% | +0.038 | +0.012 to +0.063 | $+262.61 | PASSES |
| Edge (model beats the ask by 3c+) | 967 | 14.5% | 11.7% | +0.028 | +0.011 to +0.045 | $+269.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0889 vs market 0.0935 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1157, bias $-0.03, sd $0.48 (set BASIS_SD near 0)
- spot at open: n=1156, bias $-5.08, sd $20.57 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1339 | 675 | 55% | 57% |
| 60%-70% | 1225 | 731 | 65% | 70% |
| 70%-80% | 1026 | 669 | 75% | 80% |
| 80%-90% | 1900 | 825 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1109 | 5321 | 0.1585 | 0.1607 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1157 (1109 with decision logging, v16+)
- Markets with a signal: 448
- Alerts attempted: 200 · delivered: 195 · delivery failed: 5
- Simulated fills (quote available, size not verified): 62
- Expired alerts: 133 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 179 markets, would have won 116, +79.25 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 96 markets, would have won 71, +207.48 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 11 markets, would have won 8, +14.02 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 177/195 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1143 · valid comparisons: 1084
- Missing/untrusted: 25 sampling gaps (>6s hole or <20 samples), 34 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.06, typical gap $4.61, worst $21.03
- Coinbase would have named the wrong winner: 42/1084 (3.9%)
- Rounds settling within $10 of the target: 171, wrong winner 41 (24%)
- Rounds settling within $25 of the target: 423, wrong winner 42 (10%)
- Rounds settling within $50 of the target: 688, wrong winner 42 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 195 (goal: 300)
- Simulated paper trades: 62 · no-trade (expired/unconfirmed): 133
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 29/62 = 47% vs break-even 47.2% (price paid + fee)
- Paper P&L after fees: -6.90 at $10 a trade · max drawdown: -74.45

## Ticket speed (measured, not assumed)

- Tickets: 200
- Coinbase trade -> we received it: median 1011 ms (worst 9137)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 85/195 | 110 | 0 | +76.40 |
| 10s | 83/195 | 112 | 0 | +47.04 |
| 20s | 76/195 | 119 | 0 | +46.83 |
| 30s | 62/195 | 133 | 0 | -6.90 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 104 · loops: 171547 · loops over 5s: 19 (0.01%)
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
