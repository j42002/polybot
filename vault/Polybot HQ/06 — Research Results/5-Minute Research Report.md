---
polybot_auto: true
updated: 2026-12-07 09:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-07 09:32 UTC | 15947 checkpoints logged | 15356 graded | 3246 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3198 settled rounds observed · 489 alerts (482 delivered) · **126 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3058 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 258
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 3198 rounds -> model sharper
3. **Simulated profit after fees:** -180.91 on 126 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 126 trades at the live 0.11 coefficient -191.67 · zero fee -112.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 219/482 · 10s 206/482 · 20s 174/482 · 30s 126/482
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 302 runs, stalls over 5s 23/498227 loops, longest BTC price gap 21.8s · checks with no market quote 476/15675 (book fallback used 5965) · bad close samples 64 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 126/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 126/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 290/481 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 126 tickets at every delay (right 52/126): 5s -196.87 · 10s -202.07 · 20s -186.77 · 30s -180.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 93, of which right 64/93. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2937 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2900 | 66.9% | 65.4% | +0.015 | -0.002 to +0.031 | $+430.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 2903 | 68.0% | 67.6% | +0.004 | -0.012 to +0.021 | $+122.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1505 | 45.5% | 38.8% | +0.067 | +0.044 to +0.089 | $+1006.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 621 | 63.0% | 50.7% | +0.123 | +0.085 to +0.160 | $+762.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2103 -> **model is sharper**

## 3:30 left (3100 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3052 | 66.1% | 64.3% | +0.017 | +0.002 to +0.032 | $+525.29 | PASSES |
| Lean (bet the side BTC is on now) | 3058 | 72.7% | 71.7% | +0.010 | -0.006 to +0.025 | $+298.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1786 | 37.9% | 33.3% | +0.046 | +0.026 to +0.066 | $+820.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 344 | 62.5% | 51.3% | +0.112 | +0.063 to +0.162 | $+385.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1833 vs market 0.1873 -> **model is sharper**

## 3:00 left (3124 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3062 | 67.2% | 64.0% | +0.033 | +0.018 to +0.047 | $+996.50 | PASSES |
| Lean (bet the side BTC is on now) | 3066 | 75.9% | 75.4% | +0.005 | -0.009 to +0.020 | $+158.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1985 | 31.8% | 28.4% | +0.034 | +0.017 to +0.051 | $+676.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 128 | 87.5% | 72.1% | +0.154 | +0.095 to +0.212 | $+196.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1663 -> **model is sharper**

## 2:00 left (3120 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2876 | 60.7% | 59.3% | +0.014 | +0.001 to +0.027 | $+407.47 | PASSES |
| Lean (bet the side BTC is on now) | 2819 | 82.0% | 80.3% | +0.017 | +0.003 to +0.030 | $+475.64 | PASSES |
| Edge (model beats the ask by 3c+) | 2353 | 20.7% | 19.4% | +0.014 | +0.001 to +0.027 | $+326.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1281 -> **market is sharper**

## 1:00 left (3075 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2247 | 49.2% | 45.9% | +0.033 | +0.021 to +0.046 | $+745.12 | PASSES |
| Lean (bet the side BTC is on now) | 1838 | 86.5% | 81.4% | +0.050 | +0.035 to +0.066 | $+922.37 | PASSES |
| Edge (model beats the ask by 3c+) | 2710 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+809.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3215, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3214, bias $-4.80, sd $38.40 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3750 | 1896 | 55% | 57% |
| 60%-70% | 3361 | 2034 | 65% | 71% |
| 70%-80% | 2776 | 1844 | 75% | 82% |
| 80%-90% | 5458 | 2423 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3198 | 15176 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3246 (3198 with decision logging, v16+)
- Markets with a signal: 1064
- Alerts attempted: 489 · delivered: 482 · delivery failed: 7
- Simulated fills (quote available, size not verified): 126
- Expired alerts: 356 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 419 markets, would have won 284, +357.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 212 markets, would have won 168, +571.17 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 442/482 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3316 · valid comparisons: 3058
- Missing/untrusted: 64 sampling gaps (>6s hole or <20 samples), 162 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.25, typical gap $8.55, worst $359.05
- Coinbase would have named the wrong winner: 88/3058 (2.9%)
- Rounds settling within $10 of the target: 325, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 812, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1423, wrong winner 88 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 481 (goal: 300)
- Simulated paper trades: 126 · no-trade (expired/unconfirmed): 355
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/126 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -180.91 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 489
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 219/481 | 262 | 0 | +178.94 |
| 10s | 206/481 | 275 | 0 | +142.15 |
| 20s | 174/481 | 307 | 0 | -24.41 |
| 30s | 126/481 | 355 | 0 | -180.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 302 · loops: 498227 · loops over 5s: 23 (0.00%)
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
