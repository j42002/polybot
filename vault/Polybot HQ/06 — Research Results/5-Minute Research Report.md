---
polybot_auto: true
updated: 2026-12-02 16:39 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-02 15:47 UTC | 9773 checkpoints logged | 9442 graded | 1991 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1943 settled rounds observed · 318 alerts (312 delivered) · **100 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 71/1893 valid rounds (3.8%) where Coinbase points at the wrong winner · missing 105
2. **Model vs market accuracy (Brier, lower is better):** model 0.1564 vs market 0.1579 on 1943 rounds -> model sharper
3. **Simulated profit after fees:** -127.91 on 100 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.55 to +0.99
4. **Quote available at simulated tap (size not verified):** 5s 155/312 · 10s 146/312 · 20s 132/312 · 30s 100/312
5. **Max drawdown:** -184.12
6. **Loop health and missing data:** 182 runs, stalls over 5s 20/300236 loops, longest BTC price gap 21.8s · checks with no market quote 234/9501 (book fallback used 3924) · bad close samples 41 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 100/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 100/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 186/312 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 100 tickets at every delay (right 42/100): 5s -144.10 · 10s -146.08 · 20s -140.74 · 30s -127.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 55, of which right 35/55. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1826 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1823 | 67.6% | 65.8% | +0.018 | -0.003 to +0.039 | $+327.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 1826 | 67.9% | 68.0% | -0.001 | -0.022 to +0.020 | $-16.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 984 | 45.7% | 40.1% | +0.056 | +0.029 to +0.084 | $+554.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 432 | 63.0% | 51.5% | +0.114 | +0.069 to +0.160 | $+493.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2026 vs market 0.2078 -> **model is sharper**

## 3:30 left (1907 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1898 | 65.5% | 64.5% | +0.010 | -0.009 to +0.030 | $+196.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 1904 | 72.3% | 72.2% | +0.000 | -0.019 to +0.020 | $+8.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1131 | 36.2% | 33.6% | +0.025 | +0.001 to +0.050 | $+288.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 203 | 54.7% | 50.6% | +0.041 | -0.026 to +0.108 | $+82.58 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1848 -> **model is sharper**

## 3:00 left (1911 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1893 | 66.8% | 63.7% | +0.032 | +0.014 to +0.050 | $+600.11 | PASSES |
| Lean (bet the side BTC is on now) | 1896 | 75.9% | 75.4% | +0.005 | -0.014 to +0.023 | $+89.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1246 | 32.3% | 29.3% | +0.029 | +0.008 to +0.051 | $+367.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 86.1% | 71.9% | +0.142 | +0.074 to +0.211 | $+143.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1657 -> **model is sharper**

## 2:00 left (1913 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1781 | 60.0% | 58.6% | +0.014 | -0.003 to +0.031 | $+250.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 1739 | 81.5% | 80.5% | +0.010 | -0.007 to +0.027 | $+175.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1446 | 20.7% | 19.6% | +0.011 | -0.005 to +0.028 | $+164.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 54 | 85.2% | 72.6% | +0.125 | +0.029 to +0.222 | $+67.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1298 vs market 0.1284 -> **market is sharper**

## 1:00 left (1885 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1393 | 48.5% | 45.8% | +0.026 | +0.010 to +0.043 | $+368.61 | PASSES |
| Lean (bet the side BTC is on now) | 1140 | 84.6% | 81.3% | +0.033 | +0.013 to +0.053 | $+378.62 | PASSES |
| Edge (model beats the ask by 3c+) | 1686 | 14.1% | 11.4% | +0.027 | +0.015 to +0.039 | $+458.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0883 vs market 0.0921 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1991, bias $-0.02, sd $0.37 (set BASIS_SD near 0)
- spot at open: n=1990, bias $-5.69, sd $22.06 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2195 | 1109 | 55% | 56% |
| 60%-70% | 2039 | 1212 | 65% | 70% |
| 70%-80% | 1723 | 1136 | 75% | 80% |
| 80%-90% | 3474 | 1484 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1943 | 9262 | 0.1564 | 0.1579 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1991 (1943 with decision logging, v16+)
- Markets with a signal: 703
- Alerts attempted: 318 · delivered: 312 · delivery failed: 6
- Simulated fills (quote available, size not verified): 100
- Expired alerts: 212 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 277 markets, would have won 178, +121.06 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 148 markets, would have won 112, +332.62 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 279/312 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1998 · valid comparisons: 1893
- Missing/untrusted: 41 sampling gaps (>6s hole or <20 samples), 64 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.86, typical gap $5.03, worst $23.86
- Coinbase would have named the wrong winner: 71/1893 (3.8%)
- Rounds settling within $10 of the target: 256, wrong winner 67 (26%)
- Rounds settling within $25 of the target: 629, wrong winner 71 (11%)
- Rounds settling within $50 of the target: 1082, wrong winner 71 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 312 (goal: 300)
- Simulated paper trades: 100 · no-trade (expired/unconfirmed): 212
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/100 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -127.91 at $10 a trade · max drawdown: -184.12

## Ticket speed (measured, not assumed)

- Tickets: 318
- Coinbase trade -> we received it: median 1022 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 155/312 | 157 | 0 | -9.82 |
| 10s | 146/312 | 166 | 0 | -44.93 |
| 20s | 132/312 | 180 | 0 | -41.94 |
| 30s | 100/312 | 212 | 0 | -127.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 182 · loops: 300236 · loops over 5s: 20 (0.01%)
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
