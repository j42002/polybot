---
polybot_auto: true
updated: 2026-12-08 23:46 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-08 23:29 UTC | 18034 checkpoints logged | 17368 graded | 3675 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3627 settled rounds observed · 538 alerts (531 delivered) · **142 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3465 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 291
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1582 on 3627 rounds -> model sharper
3. **Simulated profit after fees:** -174.81 on 142 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.16 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 142 trades at the live 0.11 coefficient -187.01 · zero fee -97.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 248/531 · 10s 232/531 · 20s 196/531 · 30s 142/531
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 342 runs, stalls over 5s 32/564212 loops, longest BTC price gap 21.8s · checks with no market quote 557/17762 (book fallback used 6810) · bad close samples 72 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 142/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 142/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 320/530 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 142 tickets at every delay (right 59/142): 5s -207.87 · 10s -212.93 · 20s -198.87 · 30s -174.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 106, of which right 75/106. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3312 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3275 | 66.6% | 65.5% | +0.011 | -0.005 to +0.027 | $+364.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 3278 | 68.0% | 67.7% | +0.003 | -0.012 to +0.019 | $+106.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1665 | 45.0% | 38.2% | +0.068 | +0.046 to +0.089 | $+1128.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 665 | 62.9% | 50.5% | +0.124 | +0.087 to +0.160 | $+823.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2111 -> **model is sharper**

## 3:30 left (3511 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3463 | 66.5% | 64.5% | +0.020 | +0.006 to +0.034 | $+691.72 | PASSES |
| Lean (bet the side BTC is on now) | 3469 | 72.8% | 71.8% | +0.011 | -0.004 to +0.025 | $+371.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2016 | 37.4% | 32.9% | +0.045 | +0.027 to +0.063 | $+908.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 384 | 62.5% | 51.5% | +0.110 | +0.063 to +0.157 | $+422.55 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1866 -> **model is sharper**

## 3:00 left (3536 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3471 | 67.0% | 64.1% | +0.030 | +0.016 to +0.043 | $+1024.07 | PASSES |
| Lean (bet the side BTC is on now) | 3475 | 75.8% | 75.4% | +0.004 | -0.010 to +0.017 | $+123.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2237 | 31.4% | 28.0% | +0.035 | +0.018 to +0.051 | $+772.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 139 | 87.1% | 72.1% | +0.149 | +0.092 to +0.206 | $+207.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1669 -> **model is sharper**

## 2:00 left (3530 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3255 | 61.0% | 59.2% | +0.018 | +0.006 to +0.030 | $+583.72 | PASSES |
| Lean (bet the side BTC is on now) | 3190 | 82.1% | 80.2% | +0.019 | +0.006 to +0.031 | $+593.10 | PASSES |
| Edge (model beats the ask by 3c+) | 2662 | 20.7% | 19.2% | +0.015 | +0.003 to +0.028 | $+403.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 88 | 89.8% | 72.9% | +0.169 | +0.104 to +0.233 | $+148.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1274 -> **market is sharper**

## 1:00 left (3479 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2552 | 49.5% | 46.1% | +0.034 | +0.022 to +0.046 | $+870.52 | PASSES |
| Lean (bet the side BTC is on now) | 2088 | 86.4% | 81.4% | +0.050 | +0.035 to +0.064 | $+1041.39 | PASSES |
| Edge (model beats the ask by 3c+) | 3062 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+920.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3644, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3643, bias $-4.35, sd $37.00 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4285 | 2160 | 55% | 57% |
| 60%-70% | 3811 | 2305 | 65% | 70% |
| 70%-80% | 3097 | 2073 | 75% | 82% |
| 80%-90% | 6164 | 2742 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3627 | 17188 | 0.1546 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3675 (3627 with decision logging, v16+)
- Markets with a signal: 1157
- Alerts attempted: 538 · delivered: 531 · delivery failed: 7
- Simulated fills (quote available, size not verified): 142
- Expired alerts: 389 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 462 markets, would have won 313, +405.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 218 markets, would have won 174, +593.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 490/531 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3756 · valid comparisons: 3465
- Missing/untrusted: 72 sampling gaps (>6s hole or <20 samples), 187 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.74, typical gap $8.22, worst $359.05
- Coinbase would have named the wrong winner: 91/3465 (2.6%)
- Rounds settling within $10 of the target: 359, wrong winner 85 (24%)
- Rounds settling within $25 of the target: 900, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1590, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 530 (goal: 300)
- Simulated paper trades: 142 · no-trade (expired/unconfirmed): 388
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 59/142 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -174.81 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 538
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 248/530 | 282 | 0 | +255.79 |
| 10s | 232/530 | 298 | 0 | +197.81 |
| 20s | 196/530 | 334 | 0 | +30.03 |
| 30s | 142/530 | 388 | 0 | -174.81 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 342 · loops: 564212 · loops over 5s: 32 (0.01%)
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
