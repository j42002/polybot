---
polybot_auto: true
updated: 2026-12-06 04:09 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-06 04:08 UTC | 14326 checkpoints logged | 13760 graded | 2911 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2863 settled rounds observed · 447 alerts (440 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2765 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 211
2. **Model vs market accuracy (Brier, lower is better):** model 0.1558 vs market 0.1589 on 2863 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 205/440 · 10s 193/440 · 20s 166/440 · 30s 121/440
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 271 runs, stalls over 5s 23/447077 loops, longest BTC price gap 21.8s · checks with no market quote 434/14054 (book fallback used 5620) · bad close samples 57 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 260/438 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 84, of which right 57/84. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2626 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2614 | 66.8% | 65.3% | +0.015 | -0.002 to +0.033 | $+400.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2617 | 67.9% | 67.5% | +0.004 | -0.013 to +0.022 | $+109.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1352 | 45.9% | 39.2% | +0.067 | +0.043 to +0.091 | $+905.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 572 | 62.4% | 50.8% | +0.116 | +0.077 to +0.155 | $+664.44 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2108 -> **model is sharper**

## 3:30 left (2780 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2759 | 65.7% | 64.3% | +0.015 | -0.001 to +0.031 | $+406.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 2765 | 72.4% | 71.6% | +0.008 | -0.008 to +0.025 | $+233.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1617 | 38.0% | 33.5% | +0.045 | +0.024 to +0.065 | $+724.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 316 | 60.8% | 51.1% | +0.096 | +0.044 to +0.149 | $+304.63 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1886 -> **model is sharper**

## 3:00 left (2801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2768 | 67.4% | 63.9% | +0.035 | +0.020 to +0.050 | $+976.69 | PASSES |
| Lean (bet the side BTC is on now) | 2771 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+192.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1791 | 32.3% | 28.8% | +0.034 | +0.016 to +0.053 | $+615.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1673 -> **model is sharper**

## 2:00 left (2796 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2599 | 60.9% | 59.4% | +0.015 | +0.001 to +0.028 | $+379.03 | PASSES |
| Lean (bet the side BTC is on now) | 2551 | 81.8% | 80.2% | +0.016 | +0.002 to +0.030 | $+402.71 | PASSES |
| Edge (model beats the ask by 3c+) | 2115 | 20.8% | 19.7% | +0.011 | -0.003 to +0.025 | $+230.26 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1279 -> **market is sharper**

## 1:00 left (2757 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2026 | 49.4% | 46.2% | +0.032 | +0.018 to +0.045 | $+645.46 | PASSES |
| Lean (bet the side BTC is on now) | 1671 | 86.2% | 81.5% | +0.047 | +0.030 to +0.063 | $+779.26 | PASSES |
| Edge (model beats the ask by 3c+) | 2450 | 14.6% | 11.8% | +0.028 | +0.018 to +0.038 | $+679.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0839 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2906, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2905, bias $-5.06, sd $39.20 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3349 | 1704 | 55% | 57% |
| 60%-70% | 3031 | 1833 | 65% | 71% |
| 70%-80% | 2490 | 1653 | 75% | 81% |
| 80%-90% | 4879 | 2170 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2863 | 13580 | 0.1558 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2911 (2863 with decision logging, v16+)
- Markets with a signal: 983
- Alerts attempted: 447 · delivered: 440 · delivery failed: 7
- Simulated fills (quote available, size not verified): 121
- Expired alerts: 319 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 391 markets, would have won 262, +299.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 198 markets, would have won 155, +512.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 402/440 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2976 · valid comparisons: 2765
- Missing/untrusted: 57 sampling gaps (>6s hole or <20 samples), 146 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.48, typical gap $8.88, worst $359.05
- Coinbase would have named the wrong winner: 83/2765 (3.0%)
- Rounds settling within $10 of the target: 303, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 753, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1318, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 438 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 318
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 447
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 204/438 | 234 | 0 | +107.45 |
| 10s | 192/438 | 246 | 0 | +75.71 |
| 20s | 165/438 | 273 | 0 | -25.13 |
| 30s | 120/438 | 318 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 271 · loops: 447077 · loops over 5s: 23 (0.01%)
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
