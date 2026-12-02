---
polybot_auto: true
updated: 2026-12-02 23:37 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-02 23:19 UTC | 10197 checkpoints logged | 9858 graded | 2077 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2029 settled rounds observed · 325 alerts (319 delivered) · **101 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 72/1978 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 108
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1577 on 2029 rounds -> model sharper
3. **Simulated profit after fees:** -138.56 on 101 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.62 to +0.88
4. **Quote available at simulated tap (size not verified):** 5s 160/319 · 10s 151/319 · 20s 135/319 · 30s 102/319
5. **Max drawdown:** -186.69
6. **Loop health and missing data:** 190 runs, stalls over 5s 20/313436 loops, longest BTC price gap 21.8s · checks with no market quote 243/9925 (book fallback used 4088) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 101/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 101/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 191/318 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 101 tickets at every delay (right 42/101): 5s -154.66 · 10s -156.64 · 20s -151.39 · 30s -138.56. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1907 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1904 | 67.5% | 65.9% | +0.017 | -0.004 to +0.037 | $+320.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 1907 | 67.7% | 68.1% | -0.004 | -0.024 to +0.017 | $-74.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1013 | 45.4% | 39.8% | +0.056 | +0.029 to +0.083 | $+567.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 437 | 63.2% | 51.5% | +0.117 | +0.072 to +0.162 | $+510.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2029 vs market 0.2081 -> **model is sharper**

## 3:30 left (1990 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1981 | 66.1% | 64.7% | +0.014 | -0.004 to +0.033 | $+286.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 1987 | 72.4% | 72.3% | +0.001 | -0.018 to +0.020 | $+12.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1174 | 36.2% | 33.3% | +0.029 | +0.005 to +0.053 | $+340.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 211 | 55.9% | 50.7% | +0.053 | -0.013 to +0.118 | $+110.83 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1848 -> **model is sharper**

## 3:00 left (1996 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1978 | 67.0% | 64.0% | +0.031 | +0.013 to +0.049 | $+610.05 | PASSES |
| Lean (bet the side BTC is on now) | 1981 | 76.0% | 75.6% | +0.003 | -0.015 to +0.021 | $+63.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1300 | 32.0% | 29.0% | +0.030 | +0.009 to +0.051 | $+385.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 86.4% | 71.9% | +0.145 | +0.078 to +0.212 | $+149.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1639 vs market 0.1651 -> **model is sharper**

## 2:00 left (1998 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1859 | 60.2% | 58.8% | +0.014 | -0.002 to +0.031 | $+265.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 1817 | 81.5% | 80.7% | +0.008 | -0.009 to +0.025 | $+142.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1518 | 20.6% | 19.4% | +0.012 | -0.005 to +0.028 | $+176.85 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 56 | 85.7% | 72.6% | +0.131 | +0.038 to +0.224 | $+73.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1280 -> **market is sharper**

## 1:00 left (1967 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1450 | 48.3% | 45.7% | +0.026 | +0.010 to +0.042 | $+375.02 | PASSES |
| Lean (bet the side BTC is on now) | 1188 | 84.6% | 81.4% | +0.032 | +0.012 to +0.051 | $+376.94 | PASSES |
| Edge (model beats the ask by 3c+) | 1764 | 13.9% | 11.3% | +0.026 | +0.014 to +0.038 | $+463.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0887 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2077, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2076, bias $-5.57, sd $21.93 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2273 | 1151 | 55% | 56% |
| 60%-70% | 2135 | 1270 | 65% | 69% |
| 70%-80% | 1803 | 1194 | 75% | 81% |
| 80%-90% | 3636 | 1554 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2029 | 9678 | 0.1562 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2077 (2029 with decision logging, v16+)
- Markets with a signal: 719
- Alerts attempted: 325 · delivered: 319 · delivery failed: 6
- Simulated fills (quote available, size not verified): 102
- Expired alerts: 217 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 284 markets, would have won 184, +139.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 152 markets, would have won 116, +351.30 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 286/319 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2086 · valid comparisons: 1978
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 66 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.71, typical gap $5.00, worst $23.86
- Coinbase would have named the wrong winner: 72/1978 (3.6%)
- Rounds settling within $10 of the target: 267, wrong winner 68 (25%)
- Rounds settling within $25 of the target: 657, wrong winner 72 (11%)
- Rounds settling within $50 of the target: 1127, wrong winner 72 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 318 (goal: 300)
- Simulated paper trades: 101 · no-trade (expired/unconfirmed): 217
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/101 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -138.56 at $10 a trade · max drawdown: -186.69

## Ticket speed (measured, not assumed)

- Tickets: 325
- Coinbase trade -> we received it: median 1005 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 159/318 | 159 | 0 | +17.02 |
| 10s | 150/318 | 168 | 0 | -18.09 |
| 20s | 134/318 | 184 | 0 | -43.82 |
| 30s | 101/318 | 217 | 0 | -138.56 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 190 · loops: 313436 · loops over 5s: 20 (0.01%)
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
