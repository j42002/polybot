---
polybot_auto: true
updated: 2026-12-02 22:39 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-02 22:22 UTC | 10143 checkpoints logged | 9803 graded | 2066 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2018 settled rounds observed · 324 alerts (318 delivered) · **101 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 72/1966 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 109
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1582 on 2018 rounds -> model sharper
3. **Simulated profit after fees:** -138.56 on 101 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.62 to +0.88
4. **Quote available at simulated tap (size not verified):** 5s 159/318 · 10s 150/318 · 20s 134/318 · 30s 101/318
5. **Max drawdown:** -186.69
6. **Loop health and missing data:** 189 runs, stalls over 5s 20/311786 loops, longest BTC price gap 21.8s · checks with no market quote 243/9871 (book fallback used 4059) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 101/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 101/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 191/318 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 101 tickets at every delay (right 42/101): 5s -154.66 · 10s -156.64 · 20s -151.39 · 30s -138.56. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1896 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1893 | 67.6% | 65.8% | +0.017 | -0.003 to +0.038 | $+330.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 1896 | 67.7% | 68.1% | -0.003 | -0.024 to +0.017 | $-64.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1008 | 45.5% | 39.8% | +0.057 | +0.029 to +0.084 | $+573.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 437 | 63.2% | 51.5% | +0.117 | +0.072 to +0.162 | $+510.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2032 vs market 0.2085 -> **model is sharper**

## 3:30 left (1979 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1970 | 66.1% | 64.6% | +0.015 | -0.004 to +0.034 | $+290.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 1976 | 72.3% | 72.2% | +0.001 | -0.018 to +0.020 | $+14.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1166 | 36.4% | 33.4% | +0.030 | +0.006 to +0.055 | $+353.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 211 | 55.9% | 50.7% | +0.053 | -0.013 to +0.118 | $+110.83 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1854 -> **model is sharper**

## 3:00 left (1985 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1967 | 67.0% | 63.9% | +0.031 | +0.013 to +0.049 | $+605.50 | PASSES |
| Lean (bet the side BTC is on now) | 1970 | 75.9% | 75.6% | +0.003 | -0.015 to +0.021 | $+56.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1293 | 32.1% | 29.1% | +0.030 | +0.009 to +0.051 | $+388.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 86.4% | 71.9% | +0.145 | +0.078 to +0.212 | $+149.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1657 -> **model is sharper**

## 2:00 left (1987 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1848 | 60.2% | 58.7% | +0.014 | -0.002 to +0.031 | $+263.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 1806 | 81.3% | 80.6% | +0.007 | -0.010 to +0.024 | $+133.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1508 | 20.6% | 19.4% | +0.012 | -0.004 to +0.029 | $+182.30 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 55 | 85.5% | 72.5% | +0.130 | +0.035 to +0.224 | $+71.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1301 vs market 0.1286 -> **market is sharper**

## 1:00 left (1956 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1445 | 48.4% | 45.8% | +0.027 | +0.011 to +0.043 | $+387.94 | PASSES |
| Lean (bet the side BTC is on now) | 1183 | 84.6% | 81.4% | +0.032 | +0.012 to +0.052 | $+378.01 | PASSES |
| Edge (model beats the ask by 3c+) | 1755 | 14.0% | 11.3% | +0.027 | +0.015 to +0.039 | $+466.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0886 vs market 0.0919 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2066, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2065, bias $-5.58, sd $21.96 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2264 | 1147 | 55% | 56% |
| 60%-70% | 2125 | 1264 | 65% | 69% |
| 70%-80% | 1794 | 1188 | 75% | 81% |
| 80%-90% | 3609 | 1545 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2018 | 9623 | 0.1565 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2066 (2018 with decision logging, v16+)
- Markets with a signal: 718
- Alerts attempted: 324 · delivered: 318 · delivery failed: 6
- Simulated fills (quote available, size not verified): 101
- Expired alerts: 217 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 283 markets, would have won 183, +137.84 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 152 markets, would have won 116, +351.30 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 285/318 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2075 · valid comparisons: 1966
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 67 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.74, typical gap $5.01, worst $23.86
- Coinbase would have named the wrong winner: 72/1966 (3.7%)
- Rounds settling within $10 of the target: 265, wrong winner 68 (26%)
- Rounds settling within $25 of the target: 654, wrong winner 72 (11%)
- Rounds settling within $50 of the target: 1122, wrong winner 72 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 318 (goal: 300)
- Simulated paper trades: 101 · no-trade (expired/unconfirmed): 217
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/101 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -138.56 at $10 a trade · max drawdown: -186.69

## Ticket speed (measured, not assumed)

- Tickets: 324
- Coinbase trade -> we received it: median 1011 ms (worst 11434)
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

- Runs: 189 · loops: 311786 · loops over 5s: 20 (0.01%)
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
