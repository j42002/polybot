---
polybot_auto: true
updated: 2026-12-09 18:14 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-09 17:31 UTC | 19024 checkpoints logged | 18323 graded | 3876 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3828 settled rounds observed · 574 alerts (566 delivered) · **148 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 93/3657 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 308
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 3828 rounds -> model sharper
3. **Simulated profit after fees:** -164.47 on 148 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.01 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 148 trades at the live 0.11 coefficient -177.19 · zero fee -84.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 259/566 · 10s 240/566 · 20s 203/566 · 30s 148/566
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 361 runs, stalls over 5s 33/595558 loops, longest BTC price gap 21.8s · checks with no market quote 587/18752 (book fallback used 7204) · bad close samples 76 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 148/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 148/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 343/564 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 148 tickets at every delay (right 62/148): 5s -200.58 · 10s -208.21 · 20s -194.07 · 30s -164.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 111, of which right 77/111. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3496 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3459 | 66.4% | 65.5% | +0.009 | -0.007 to +0.024 | $+295.40 | NO EDGE |
| Lean (bet the side BTC is on now) | 3462 | 67.9% | 67.6% | +0.002 | -0.013 to +0.018 | $+79.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1760 | 45.1% | 38.2% | +0.069 | +0.048 to +0.090 | $+1212.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 699 | 63.1% | 50.6% | +0.125 | +0.090 to +0.160 | $+873.80 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2114 -> **model is sharper**

## 3:30 left (3705 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3657 | 66.5% | 64.5% | +0.020 | +0.006 to +0.034 | $+745.73 | PASSES |
| Lean (bet the side BTC is on now) | 3663 | 73.0% | 71.8% | +0.012 | -0.002 to +0.026 | $+435.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2132 | 37.6% | 32.9% | +0.048 | +0.030 to +0.065 | $+1014.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 412 | 62.6% | 51.3% | +0.113 | +0.067 to +0.158 | $+464.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1868 -> **model is sharper**

## 3:00 left (3729 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3663 | 66.9% | 63.9% | +0.030 | +0.017 to +0.043 | $+1101.17 | PASSES |
| Lean (bet the side BTC is on now) | 3667 | 75.9% | 75.4% | +0.005 | -0.008 to +0.018 | $+184.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2367 | 31.7% | 28.0% | +0.037 | +0.021 to +0.052 | $+864.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 147 | 87.8% | 72.3% | +0.154 | +0.100 to +0.209 | $+226.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1671 -> **model is sharper**

## 2:00 left (3724 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3438 | 61.2% | 59.0% | +0.022 | +0.010 to +0.034 | $+748.28 | PASSES |
| Lean (bet the side BTC is on now) | 3370 | 82.2% | 80.2% | +0.020 | +0.008 to +0.032 | $+668.33 | PASSES |
| Edge (model beats the ask by 3c+) | 2800 | 20.8% | 19.2% | +0.016 | +0.004 to +0.028 | $+439.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 94 | 90.4% | 73.1% | +0.174 | +0.113 to +0.234 | $+163.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1269 -> **market is sharper**

## 1:00 left (3669 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2696 | 49.3% | 45.9% | +0.035 | +0.023 to +0.046 | $+930.44 | PASSES |
| Lean (bet the side BTC is on now) | 2206 | 86.5% | 81.4% | +0.051 | +0.037 to +0.065 | $+1128.92 | PASSES |
| Edge (model beats the ask by 3c+) | 3238 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+977.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3845, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3844, bias $-4.14, sd $36.48 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4504 | 2275 | 55% | 57% |
| 60%-70% | 4054 | 2450 | 65% | 70% |
| 70%-80% | 3268 | 2191 | 75% | 82% |
| 80%-90% | 6486 | 2894 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3828 | 18143 | 0.1544 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3876 (3828 with decision logging, v16+)
- Markets with a signal: 1226
- Alerts attempted: 574 · delivered: 566 · delivery failed: 8
- Simulated fills (quote available, size not verified): 148
- Expired alerts: 418 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 490 markets, would have won 334, +438.01 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 229 markets, would have won 183, +630.09 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 524/566 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3965 · valid comparisons: 3657
- Missing/untrusted: 76 sampling gaps (>6s hole or <20 samples), 200 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.47, typical gap $8.14, worst $359.05
- Coinbase would have named the wrong winner: 93/3657 (2.5%)
- Rounds settling within $10 of the target: 375, wrong winner 87 (23%)
- Rounds settling within $25 of the target: 943, wrong winner 93 (10%)
- Rounds settling within $50 of the target: 1674, wrong winner 93 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 564 (goal: 300)
- Simulated paper trades: 148 · no-trade (expired/unconfirmed): 416
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/148 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -164.47 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 574
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1592 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 259/564 | 305 | 0 | +250.47 |
| 10s | 240/564 | 324 | 0 | +207.03 |
| 20s | 203/564 | 361 | 0 | +24.27 |
| 30s | 148/564 | 416 | 0 | -164.47 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 361 · loops: 595558 · loops over 5s: 33 (0.01%)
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
