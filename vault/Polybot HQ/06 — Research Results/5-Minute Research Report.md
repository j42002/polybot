---
polybot_auto: true
updated: 2026-12-16 18:32 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-16 18:23 UTC | 28060 checkpoints logged | 26748 graded | 5709 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5661 settled rounds observed · 787 alerts (771 delivered) · **202 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 123/5407 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 516
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5661 rounds -> model sharper
3. **Simulated profit after fees:** -104.07 on 202 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.16 to +1.13
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 202 trades at the live 0.11 coefficient -121.46 · zero fee +5.98. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 380/771 · 10s 347/771 · 20s 295/771 · 30s 202/771
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 539 runs, stalls over 5s 53/889201 loops, longest BTC price gap 21.8s · checks with no market quote 1200/27788 (book fallback used 10599) · bad close samples 113 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 202/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 202/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 474/770 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 202 tickets at every delay (right 90/202): 5s -172.06 · 10s -178.25 · 20s -171.84 · 30s -104.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 178, of which right 124/178. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5100 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5060 | 66.0% | 65.7% | +0.003 | -0.010 to +0.016 | $+153.97 | NO EDGE |
| Lean (bet the side BTC is on now) | 5063 | 67.9% | 67.9% | -0.001 | -0.013 to +0.012 | $-28.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2505 | 44.4% | 37.8% | +0.066 | +0.049 to +0.083 | $+1652.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 950 | 64.1% | 50.6% | +0.135 | +0.105 to +0.165 | $+1281.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2100 -> **model is sharper**

## 3:30 left (5366 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5313 | 66.0% | 64.6% | +0.015 | +0.003 to +0.026 | $+783.87 | PASSES |
| Lean (bet the side BTC is on now) | 5319 | 72.6% | 72.0% | +0.006 | -0.006 to +0.017 | $+312.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3042 | 36.9% | 32.4% | +0.045 | +0.030 to +0.060 | $+1366.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 573 | 63.0% | 51.2% | +0.118 | +0.079 to +0.156 | $+675.50 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1881 -> **model is sharper**

## 3:00 left (5419 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5339 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1433.29 | PASSES |
| Lean (bet the side BTC is on now) | 5346 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+290.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3407 | 31.9% | 27.8% | +0.041 | +0.027 to +0.054 | $+1381.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 194 | 84.0% | 72.1% | +0.119 | +0.067 to +0.171 | $+230.55 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1687 -> **model is sharper**

## 2:00 left (5456 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5088 | 61.8% | 59.8% | +0.021 | +0.011 to +0.031 | $+1054.36 | PASSES |
| Lean (bet the side BTC is on now) | 5005 | 82.6% | 80.3% | +0.022 | +0.012 to +0.032 | $+1121.54 | PASSES |
| Edge (model beats the ask by 3c+) | 4077 | 21.1% | 19.3% | +0.018 | +0.008 to +0.028 | $+749.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 143 | 92.3% | 73.1% | +0.192 | +0.148 to +0.237 | $+274.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1275 -> **market is sharper**

## 1:00 left (5407 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4019 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1122.85 | PASSES |
| Lean (bet the side BTC is on now) | 3329 | 86.8% | 81.9% | +0.048 | +0.037 to +0.060 | $+1612.94 | PASSES |
| Edge (model beats the ask by 3c+) | 4765 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1432.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5675, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5674, bias $-2.81, sd $32.44 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6541 | 3338 | 55% | 57% |
| 60%-70% | 6044 | 3629 | 65% | 70% |
| 70%-80% | 4789 | 3235 | 75% | 83% |
| 80%-90% | 9363 | 4261 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5661 | 26568 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5709 (5661 with decision logging, v16+)
- Markets with a signal: 1697
- Alerts attempted: 787 · delivered: 771 · delivery failed: 16
- Simulated fills (quote available, size not verified): 202
- Expired alerts: 569 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 700 markets, would have won 481, +688.26 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 293 markets, would have won 236, +810.37 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 720/771 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5923 · valid comparisons: 5407
- Missing/untrusted: 113 sampling gaps (>6s hole or <20 samples), 365 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.35, worst $359.05
- Coinbase would have named the wrong winner: 123/5407 (2.3%)
- Rounds settling within $10 of the target: 606, wrong winner 117 (19%)
- Rounds settling within $25 of the target: 1484, wrong winner 123 (8%)
- Rounds settling within $50 of the target: 2629, wrong winner 123 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 770 (goal: 300)
- Simulated paper trades: 202 · no-trade (expired/unconfirmed): 568
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 90/202 = 45% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -104.07 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 787
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 380/770 | 390 | 0 | +601.80 |
| 10s | 347/770 | 423 | 0 | +545.43 |
| 20s | 295/770 | 475 | 0 | +269.87 |
| 30s | 202/770 | 568 | 0 | -104.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 539 · loops: 889201 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
