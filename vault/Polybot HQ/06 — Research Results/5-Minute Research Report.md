---
polybot_auto: true
updated: 2026-12-07 00:28 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-07 00:03 UTC | 15424 checkpoints logged | 14836 graded | 3139 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3091 settled rounds observed · 476 alerts (469 delivered) · **123 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 84/2968 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 238
2. **Model vs market accuracy (Brier, lower is better):** model 0.1551 vs market 0.1588 on 3091 rounds -> model sharper
3. **Simulated profit after fees:** -174.30 on 123 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 123 trades at the live 0.11 coefficient -184.81 · zero fee -107.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 213/469 · 10s 200/469 · 20s 170/469 · 30s 123/469
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 292 runs, stalls over 5s 23/481727 loops, longest BTC price gap 21.8s · checks with no market quote 476/15152 (book fallback used 5965) · bad close samples 61 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 123/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 123/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 280/468 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 123 tickets at every delay (right 51/123): 5s -190.29 · 10s -195.49 · 20s -180.24 · 30s -174.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 90, of which right 62/90. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2832 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2806 | 66.8% | 65.3% | +0.015 | -0.002 to +0.032 | $+417.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 2809 | 68.0% | 67.5% | +0.005 | -0.012 to +0.022 | $+143.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1453 | 45.6% | 39.0% | +0.066 | +0.043 to +0.089 | $+964.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 608 | 62.7% | 50.7% | +0.119 | +0.081 to +0.158 | $+725.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2106 -> **model is sharper**

## 3:30 left (2994 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2959 | 65.8% | 64.3% | +0.015 | -0.000 to +0.031 | $+454.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 2965 | 72.6% | 71.7% | +0.010 | -0.006 to +0.025 | $+286.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1736 | 38.0% | 33.5% | +0.045 | +0.026 to +0.065 | $+788.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 334 | 62.0% | 51.3% | +0.107 | +0.057 to +0.158 | $+357.60 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1879 -> **model is sharper**

## 3:00 left (3019 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2970 | 67.2% | 64.0% | +0.033 | +0.018 to +0.047 | $+969.84 | PASSES |
| Lean (bet the side BTC is on now) | 2974 | 75.9% | 75.3% | +0.005 | -0.009 to +0.020 | $+158.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1924 | 32.0% | 28.5% | +0.034 | +0.017 to +0.052 | $+662.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 125 | 87.2% | 72.1% | +0.151 | +0.091 to +0.211 | $+188.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1669 -> **model is sharper**

## 2:00 left (3017 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2793 | 60.7% | 59.2% | +0.015 | +0.002 to +0.028 | $+418.39 | PASSES |
| Lean (bet the side BTC is on now) | 2740 | 82.0% | 80.2% | +0.018 | +0.004 to +0.032 | $+491.97 | PASSES |
| Edge (model beats the ask by 3c+) | 2278 | 21.0% | 19.5% | +0.015 | +0.001 to +0.028 | $+335.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 80 | 88.8% | 72.6% | +0.161 | +0.091 to +0.231 | $+128.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1287 vs market 0.1284 -> **market is sharper**

## 1:00 left (2974 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2180 | 49.4% | 46.2% | +0.032 | +0.020 to +0.045 | $+707.55 | PASSES |
| Lean (bet the side BTC is on now) | 1791 | 86.3% | 81.4% | +0.049 | +0.034 to +0.065 | $+882.65 | PASSES |
| Edge (model beats the ask by 3c+) | 2628 | 14.8% | 11.8% | +0.030 | +0.020 to +0.040 | $+788.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3120, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3119, bias $-4.84, sd $38.57 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3620 | 1836 | 55% | 57% |
| 60%-70% | 3254 | 1967 | 65% | 71% |
| 70%-80% | 2676 | 1773 | 75% | 82% |
| 80%-90% | 5275 | 2343 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3091 | 14656 | 0.1551 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3139 (3091 with decision logging, v16+)
- Markets with a signal: 1040
- Alerts attempted: 476 · delivered: 469 · delivery failed: 7
- Simulated fills (quote available, size not verified): 123
- Expired alerts: 346 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 408 markets, would have won 274, +320.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 209 markets, would have won 166, +568.45 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 429/469 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3206 · valid comparisons: 2968
- Missing/untrusted: 61 sampling gaps (>6s hole or <20 samples), 155 not settled yet, 22 without a published settlement price
- Coinbase minus settlement: bias $-4.27, typical gap $8.64, worst $359.05
- Coinbase would have named the wrong winner: 84/2968 (2.8%)
- Rounds settling within $10 of the target: 319, wrong winner 78 (24%)
- Rounds settling within $25 of the target: 795, wrong winner 84 (11%)
- Rounds settling within $50 of the target: 1387, wrong winner 84 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 468 (goal: 300)
- Simulated paper trades: 123 · no-trade (expired/unconfirmed): 345
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/123 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -174.30 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 476
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 213/468 | 255 | 0 | +165.05 |
| 10s | 200/468 | 268 | 0 | +128.26 |
| 20s | 170/468 | 298 | 0 | -7.35 |
| 30s | 123/468 | 345 | 0 | -174.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 292 · loops: 481727 · loops over 5s: 23 (0.00%)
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
