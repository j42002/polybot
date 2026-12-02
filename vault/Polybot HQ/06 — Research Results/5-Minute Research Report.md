---
polybot_auto: true
updated: 2026-12-02 03:32 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-02 02:52 UTC | 9043 checkpoints logged | 8736 graded | 1841 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1793 settled rounds observed · 310 alerts (304 delivered) · **97 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 64/1747 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 97
2. **Model vs market accuracy (Brier, lower is better):** model 0.1566 vs market 0.1589 on 1793 rounds -> model sharper
3. **Simulated profit after fees:** -114.66 on 97 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.50 to +1.13
4. **Quote available at simulated tap (size not verified):** 5s 151/304 · 10s 142/304 · 20s 128/304 · 30s 97/304
5. **Max drawdown:** -167.79
6. **Loop health and missing data:** 168 runs, stalls over 5s 20/277136 loops, longest BTC price gap 21.8s · checks with no market quote 208/8771 (book fallback used 3613) · bad close samples 38 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 97/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 97/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 182/304 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 97 tickets at every delay (right 41/97): 5s -132.82 · 10s -134.80 · 20s -127.62 · 30s -114.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 54, of which right 34/54. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1694 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1691 | 67.5% | 65.6% | +0.020 | -0.002 to +0.041 | $+330.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 1694 | 67.4% | 67.7% | -0.003 | -0.025 to +0.019 | $-48.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 918 | 47.1% | 40.9% | +0.062 | +0.033 to +0.091 | $+566.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 415 | 63.6% | 51.7% | +0.120 | +0.073 to +0.166 | $+496.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2099 -> **model is sharper**

## 3:30 left (1763 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1755 | 65.8% | 64.5% | +0.013 | -0.007 to +0.033 | $+225.71 | NO EDGE |
| Lean (bet the side BTC is on now) | 1761 | 71.9% | 72.0% | -0.001 | -0.021 to +0.019 | $-13.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1046 | 37.6% | 34.4% | +0.032 | +0.006 to +0.058 | $+333.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 197 | 55.8% | 50.7% | +0.052 | -0.017 to +0.120 | $+101.55 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1854 vs market 0.1867 -> **model is sharper**

## 3:00 left (1768 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1754 | 67.3% | 63.6% | +0.037 | +0.018 to +0.056 | $+653.31 | PASSES |
| Lean (bet the side BTC is on now) | 1756 | 75.6% | 75.3% | +0.004 | -0.015 to +0.023 | $+64.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1142 | 33.1% | 29.8% | +0.033 | +0.010 to +0.056 | $+379.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 98 | 86.7% | 71.8% | +0.149 | +0.081 to +0.217 | $+146.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1669 -> **model is sharper**

## 2:00 left (1768 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1648 | 60.1% | 58.4% | +0.017 | -0.000 to +0.034 | $+278.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 1611 | 81.4% | 80.2% | +0.012 | -0.005 to +0.030 | $+198.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1332 | 21.5% | 20.0% | +0.016 | -0.002 to +0.033 | $+210.27 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 49 | 87.8% | 72.6% | +0.151 | +0.058 to +0.244 | $+74.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1283 -> **market is sharper**

## 1:00 left (1743 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1297 | 48.4% | 45.9% | +0.026 | +0.009 to +0.042 | $+331.98 | PASSES |
| Lean (bet the side BTC is on now) | 1066 | 85.0% | 81.4% | +0.036 | +0.015 to +0.056 | $+379.22 | PASSES |
| Edge (model beats the ask by 3c+) | 1556 | 14.0% | 11.3% | +0.027 | +0.014 to +0.040 | $+419.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0874 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1841, bias $-0.02, sd $0.38 (set BASIS_SD near 0)
- spot at open: n=1840, bias $-5.74, sd $22.18 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2048 | 1039 | 55% | 56% |
| 60%-70% | 1888 | 1123 | 65% | 69% |
| 70%-80% | 1599 | 1051 | 75% | 80% |
| 80%-90% | 3190 | 1365 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1793 | 8556 | 0.1566 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1841 (1793 with decision logging, v16+)
- Markets with a signal: 676
- Alerts attempted: 310 · delivered: 304 · delivery failed: 6
- Simulated fills (quote available, size not verified): 97
- Expired alerts: 207 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 262 markets, would have won 171, +135.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 143 markets, would have won 111, +350.19 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 17 markets, would have won 12, +15.00 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 271/304 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1844 · valid comparisons: 1747
- Missing/untrusted: 38 sampling gaps (>6s hole or <20 samples), 59 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.96, typical gap $5.09, worst $23.86
- Coinbase would have named the wrong winner: 64/1747 (3.7%)
- Rounds settling within $10 of the target: 237, wrong winner 60 (25%)
- Rounds settling within $25 of the target: 593, wrong winner 64 (11%)
- Rounds settling within $50 of the target: 1007, wrong winner 64 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 304 (goal: 300)
- Simulated paper trades: 97 · no-trade (expired/unconfirmed): 207
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 41/97 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -114.66 at $10 a trade · max drawdown: -167.79

## Ticket speed (measured, not assumed)

- Tickets: 310
- Coinbase trade -> we received it: median 1027 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1561 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 151/304 | 153 | 0 | -10.74 |
| 10s | 142/304 | 162 | 0 | -45.85 |
| 20s | 128/304 | 176 | 0 | -41.02 |
| 30s | 97/304 | 207 | 0 | -114.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 168 · loops: 277136 · loops over 5s: 20 (0.01%)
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
