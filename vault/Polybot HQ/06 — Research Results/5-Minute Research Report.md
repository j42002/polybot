---
polybot_auto: true
updated: 2026-12-01 12:06 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-01 12:06 UTC | 8208 checkpoints logged | 7930 graded | 1669 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1621 settled rounds observed · 284 alerts (278 delivered) · **94 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 60/1579 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 90
2. **Model vs market accuracy (Brier, lower is better):** model 0.1579 vs market 0.1601 on 1621 rounds -> model sharper
3. **Simulated profit after fees:** -109.39 on 94 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -3.51 to +1.18
4. **Quote available at simulated tap (size not verified):** 5s 142/278 · 10s 136/278 · 20s 122/278 · 30s 94/278
5. **Max drawdown:** -157.53
6. **Loop health and missing data:** 152 runs, stalls over 5s 20/250739 loops, longest BTC price gap 21.8s · checks with no market quote 180/7936 (book fallback used 3248) · bad close samples 36 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 94/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 94/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 162/278 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 94 tickets at every delay (right 40/94): 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 48, of which right 29/48. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1543 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1540 | 67.9% | 65.5% | +0.023 | +0.001 to +0.046 | $+360.37 | PASSES |
| Lean (bet the side BTC is on now) | 1543 | 67.5% | 67.6% | -0.001 | -0.024 to +0.022 | $-16.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 845 | 47.6% | 41.4% | +0.062 | +0.032 to +0.092 | $+524.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 388 | 63.7% | 51.6% | +0.120 | +0.073 to +0.168 | $+467.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2104 -> **model is sharper**

## 3:30 left (1597 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1589 | 65.4% | 64.2% | +0.012 | -0.009 to +0.033 | $+193.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 1595 | 71.1% | 71.7% | -0.006 | -0.027 to +0.015 | $-97.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 948 | 38.4% | 34.9% | +0.035 | +0.008 to +0.063 | $+335.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 181 | 54.7% | 50.9% | +0.038 | -0.033 to +0.109 | $+68.40 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1871 vs market 0.1884 -> **model is sharper**

## 3:00 left (1602 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1590 | 66.4% | 63.0% | +0.034 | +0.014 to +0.054 | $+537.37 | PASSES |
| Lean (bet the side BTC is on now) | 1592 | 75.2% | 74.8% | +0.004 | -0.017 to +0.024 | $+56.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1029 | 33.6% | 30.4% | +0.032 | +0.008 to +0.056 | $+331.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 91 | 85.7% | 71.7% | +0.140 | +0.067 to +0.213 | $+127.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1667 vs market 0.1691 -> **model is sharper**

## 2:00 left (1606 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1502 | 60.3% | 58.5% | +0.018 | -0.000 to +0.036 | $+270.84 | NO EDGE |
| Lean (bet the side BTC is on now) | 1469 | 81.6% | 80.0% | +0.016 | -0.002 to +0.035 | $+237.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1207 | 22.1% | 20.6% | +0.015 | -0.003 to +0.034 | $+185.77 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 46 | 87.0% | 72.9% | +0.141 | +0.042 to +0.239 | $+64.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1299 vs market 0.1286 -> **market is sharper**

## 1:00 left (1582 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1178 | 48.6% | 46.4% | +0.023 | +0.005 to +0.041 | $+268.45 | PASSES |
| Lean (bet the side BTC is on now) | 974 | 84.6% | 81.2% | +0.034 | +0.012 to +0.055 | $+330.20 | PASSES |
| Edge (model beats the ask by 3c+) | 1404 | 13.9% | 11.4% | +0.025 | +0.011 to +0.038 | $+348.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0891 vs market 0.0924 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1669, bias $-0.02, sd $0.40 (set BASIS_SD near 0)
- spot at open: n=1668, bias $-5.98, sd $22.16 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1877 | 953 | 55% | 55% |
| 60%-70% | 1731 | 1024 | 65% | 69% |
| 70%-80% | 1462 | 961 | 75% | 80% |
| 80%-90% | 2849 | 1227 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1621 | 7750 | 0.1579 | 0.1601 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1669 (1621 with decision logging, v16+)
- Markets with a signal: 627
- Alerts attempted: 284 · delivered: 278 · delivery failed: 6
- Simulated fills (quote available, size not verified): 94
- Expired alerts: 184 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 247 markets, would have won 162, +137.03 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 132 markets, would have won 102, +318.21 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 16 markets, would have won 12, +21.52 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 247/278 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1669 · valid comparisons: 1579
- Missing/untrusted: 36 sampling gaps (>6s hole or <20 samples), 54 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.15, typical gap $5.18, worst $23.86
- Coinbase would have named the wrong winner: 60/1579 (3.8%)
- Rounds settling within $10 of the target: 217, wrong winner 56 (26%)
- Rounds settling within $25 of the target: 552, wrong winner 60 (11%)
- Rounds settling within $50 of the target: 930, wrong winner 60 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 278 (goal: 300)
- Simulated paper trades: 94 · no-trade (expired/unconfirmed): 184
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 40/94 = 43% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -109.39 at $10 a trade · max drawdown: -157.53

## Ticket speed (measured, not assumed)

- Tickets: 284
- Coinbase trade -> we received it: median 1040 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 142/278 | 136 | 0 | -48.88 |
| 10s | 136/278 | 142 | 0 | -54.92 |
| 20s | 122/278 | 156 | 0 | -49.39 |
| 30s | 94/278 | 184 | 0 | -109.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 152 · loops: 250739 · loops over 5s: 20 (0.01%)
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
