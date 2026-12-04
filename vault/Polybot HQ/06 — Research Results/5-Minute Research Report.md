---
polybot_auto: true
updated: 2026-12-04 08:33 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 08:33 UTC | 12027 checkpoints logged | 11594 graded | 2453 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2405 settled rounds observed · 366 alerts (360 delivered) · **108 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 78/2327 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 144
2. **Model vs market accuracy (Brier, lower is better):** model 0.1564 vs market 0.1590 on 2405 rounds -> model sharper
3. **Simulated profit after fees:** -147.02 on 108 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.82
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 108 trades at the live 0.11 coefficient -156.26 · zero fee -88.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 183/360 · 10s 173/360 · 20s 151/360 · 30s 108/360
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 225 runs, stalls over 5s 20/371186 loops, longest BTC price gap 21.8s · checks with no market quote 338/11755 (book fallback used 4782) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 108/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 108/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 215/360 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 108 tickets at every delay (right 45/108): 5s -172.34 · 10s -174.43 · 20s -159.85 · 30s -147.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 75, of which right 50/75. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2210 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2198 | 66.5% | 65.7% | +0.008 | -0.011 to +0.027 | $+167.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 2201 | 67.5% | 67.9% | -0.005 | -0.024 to +0.014 | $-104.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1151 | 45.2% | 39.3% | +0.059 | +0.034 to +0.085 | $+681.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 483 | 62.5% | 51.2% | +0.113 | +0.070 to +0.156 | $+546.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2099 -> **model is sharper**

## 3:30 left (2342 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2321 | 65.6% | 64.5% | +0.011 | -0.006 to +0.029 | $+258.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 2327 | 72.5% | 72.0% | +0.005 | -0.013 to +0.022 | $+113.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1366 | 37.3% | 33.3% | +0.040 | +0.018 to +0.063 | $+549.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 256 | 59.0% | 50.9% | +0.081 | +0.021 to +0.140 | $+206.33 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1883 -> **model is sharper**

## 3:00 left (2359 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2327 | 67.3% | 64.1% | +0.032 | +0.015 to +0.048 | $+737.92 | PASSES |
| Lean (bet the side BTC is on now) | 2330 | 75.8% | 75.5% | +0.004 | -0.013 to +0.020 | $+82.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1514 | 31.8% | 28.8% | +0.030 | +0.010 to +0.050 | $+456.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 107 | 86.0% | 72.1% | +0.139 | +0.071 to +0.206 | $+148.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1663 -> **model is sharper**

## 2:00 left (2360 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2184 | 61.0% | 59.4% | +0.016 | +0.001 to +0.031 | $+343.28 | PASSES |
| Lean (bet the side BTC is on now) | 2140 | 81.5% | 80.5% | +0.010 | -0.006 to +0.025 | $+211.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1787 | 20.9% | 19.4% | +0.014 | -0.001 to +0.030 | $+255.77 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 64 | 87.5% | 72.6% | +0.149 | +0.066 to +0.232 | $+95.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1294 -> **market is sharper**

## 1:00 left (2323 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1697 | 48.8% | 46.0% | +0.028 | +0.013 to +0.043 | $+477.88 | PASSES |
| Lean (bet the side BTC is on now) | 1394 | 85.6% | 81.4% | +0.042 | +0.024 to +0.060 | $+585.86 | PASSES |
| Edge (model beats the ask by 3c+) | 2069 | 14.1% | 11.4% | +0.026 | +0.015 to +0.037 | $+545.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0860 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2448, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2447, bias $-4.80, sd $30.41 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2740 | 1394 | 55% | 57% |
| 60%-70% | 2530 | 1525 | 65% | 70% |
| 70%-80% | 2101 | 1398 | 75% | 81% |
| 80%-90% | 4212 | 1841 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2405 | 11414 | 0.1564 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2453 (2405 with decision logging, v16+)
- Markets with a signal: 819
- Alerts attempted: 366 · delivered: 360 · delivery failed: 6
- Simulated fills (quote available, size not verified): 108
- Expired alerts: 252 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 328 markets, would have won 215, +195.80 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 168 markets, would have won 130, +415.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 327/360 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2471 · valid comparisons: 2327
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 88 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.60, typical gap $5.82, worst $109.38
- Coinbase would have named the wrong winner: 78/2327 (3.4%)
- Rounds settling within $10 of the target: 288, wrong winner 73 (25%)
- Rounds settling within $25 of the target: 708, wrong winner 78 (11%)
- Rounds settling within $50 of the target: 1215, wrong winner 78 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 360 (goal: 300)
- Simulated paper trades: 108 · no-trade (expired/unconfirmed): 252
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 45/108 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -147.02 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 366
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 183/360 | 177 | 0 | +84.16 |
| 10s | 173/360 | 187 | 0 | +59.49 |
| 20s | 151/360 | 209 | 0 | +10.93 |
| 30s | 108/360 | 252 | 0 | -147.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 225 · loops: 371186 · loops over 5s: 20 (0.01%)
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
