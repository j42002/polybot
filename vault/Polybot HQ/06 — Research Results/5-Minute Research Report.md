---
polybot_auto: true
updated: 2026-12-03 01:30 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-03 01:13 UTC | 10299 checkpoints logged | 9958 graded | 2098 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2050 settled rounds observed · 327 alerts (321 delivered) · **103 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 73/1998 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 110
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1584 on 2050 rounds -> model sharper
3. **Simulated profit after fees:** -159.66 on 103 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.77 to +0.67
4. **Quote available at simulated tap (size not verified):** 5s 161/321 · 10s 152/321 · 20s 136/321 · 30s 103/321
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 192 runs, stalls over 5s 20/316736 loops, longest BTC price gap 21.8s · checks with no market quote 248/10027 (book fallback used 4113) · bad close samples 42 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 103/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 103/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 191/321 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 103 tickets at every delay (right 42/103): 5s -175.65 · 10s -177.74 · 20s -172.49 · 30s -159.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 58, of which right 38/58. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1926 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1923 | 67.4% | 65.8% | +0.016 | -0.004 to +0.036 | $+310.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 1926 | 67.6% | 68.1% | -0.005 | -0.025 to +0.016 | $-93.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1024 | 45.4% | 39.8% | +0.056 | +0.029 to +0.083 | $+571.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 443 | 62.8% | 51.4% | +0.113 | +0.068 to +0.158 | $+501.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2031 vs market 0.2082 -> **model is sharper**

## 3:30 left (2010 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2001 | 66.1% | 64.7% | +0.015 | -0.004 to +0.033 | $+291.46 | NO EDGE |
| Lean (bet the side BTC is on now) | 2007 | 72.3% | 72.3% | +0.001 | -0.018 to +0.019 | $+13.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1188 | 36.5% | 33.4% | +0.031 | +0.007 to +0.056 | $+374.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 216 | 56.5% | 50.7% | +0.058 | -0.007 to +0.122 | $+124.70 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1853 -> **model is sharper**

## 3:00 left (2016 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1998 | 67.1% | 64.0% | +0.031 | +0.013 to +0.049 | $+618.73 | PASSES |
| Lean (bet the side BTC is on now) | 2001 | 75.9% | 75.7% | +0.002 | -0.016 to +0.020 | $+41.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1308 | 32.1% | 29.0% | +0.031 | +0.010 to +0.052 | $+402.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 86.4% | 71.9% | +0.145 | +0.078 to +0.212 | $+149.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1657 -> **model is sharper**

## 2:00 left (2019 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1879 | 60.1% | 58.7% | +0.014 | -0.002 to +0.031 | $+267.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 1837 | 81.3% | 80.6% | +0.007 | -0.010 to +0.024 | $+124.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1537 | 20.8% | 19.5% | +0.013 | -0.003 to +0.029 | $+198.99 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1289 -> **market is sharper**

## 1:00 left (1987 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1467 | 48.2% | 45.7% | +0.025 | +0.009 to +0.041 | $+372.83 | PASSES |
| Lean (bet the side BTC is on now) | 1204 | 84.7% | 81.3% | +0.035 | +0.015 to +0.054 | $+417.39 | PASSES |
| Edge (model beats the ask by 3c+) | 1782 | 14.1% | 11.4% | +0.028 | +0.016 to +0.040 | $+492.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0890 vs market 0.0930 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2098, bias $-0.02, sd $0.36 (set BASIS_SD near 0)
- spot at open: n=2097, bias $-5.52, sd $21.88 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2304 | 1165 | 55% | 56% |
| 60%-70% | 2156 | 1286 | 65% | 69% |
| 70%-80% | 1821 | 1205 | 75% | 81% |
| 80%-90% | 3666 | 1566 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2050 | 9778 | 0.1565 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2098 (2050 with decision logging, v16+)
- Markets with a signal: 730
- Alerts attempted: 327 · delivered: 321 · delivery failed: 6
- Simulated fills (quote available, size not verified): 103
- Expired alerts: 218 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 292 markets, would have won 190, +159.17 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 153 markets, would have won 117, +355.17 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 288/321 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2108 · valid comparisons: 1998
- Missing/untrusted: 42 sampling gaps (>6s hole or <20 samples), 68 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.67, typical gap $5.04, worst $23.86
- Coinbase would have named the wrong winner: 73/1998 (3.7%)
- Rounds settling within $10 of the target: 270, wrong winner 68 (25%)
- Rounds settling within $25 of the target: 667, wrong winner 73 (11%)
- Rounds settling within $50 of the target: 1142, wrong winner 73 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 321 (goal: 300)
- Simulated paper trades: 103 · no-trade (expired/unconfirmed): 218
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 42/103 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -159.66 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 327
- Coinbase trade -> we received it: median 1001 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 161/321 | 160 | 0 | -3.97 |
| 10s | 152/321 | 169 | 0 | -39.19 |
| 20s | 136/321 | 185 | 0 | -64.92 |
| 30s | 103/321 | 218 | 0 | -159.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 192 · loops: 316736 · loops over 5s: 20 (0.01%)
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
