---
polybot_auto: true
updated: 2026-11-29 02:37 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-29 01:58 UTC | 4925 checkpoints logged | 4725 graded | 997 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 949 settled rounds observed · 170 alerts (165 delivered) · **45 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 34/929 valid rounds (3.7%) where Coinbase points at the wrong winner · missing 49
2. **Model vs market accuracy (Brier, lower is better):** model 0.1593 vs market 0.1630 on 949 rounds -> model sharper
3. **Simulated profit after fees:** +48.13 on 45 trades of $10 · win rate 53% vs break-even 49%, 95% range per trade -2.35 to +4.49
4. **Quote available at simulated tap (size not verified):** 5s 60/165 · 10s 58/165 · 20s 51/165 · 30s 45/165
5. **Max drawdown:** -60.71
6. **Loop health and missing data:** 89 runs, stalls over 5s 15/146805 loops, longest BTC price gap 21.8s · checks with no market quote 104/4653 (book fallback used 1902) · bad close samples 20 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 45/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 45/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 104/164 delivered alerts (63%) vs average break-even 51% at the alert price.
- Same 45 tickets at every delay (right 24/45): 5s +39.97 · 10s +37.81 · 20s +50.28 · 30s +48.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 15, of which right 11/15. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (930 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 928 | 66.7% | 64.7% | +0.020 | -0.010 to +0.049 | $+182.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 930 | 67.1% | 67.0% | +0.001 | -0.028 to +0.031 | $+12.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 481 | 51.1% | 42.8% | +0.083 | +0.042 to +0.124 | $+399.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 233 | 66.1% | 52.1% | +0.140 | +0.078 to +0.201 | $+325.69 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2073 vs market 0.2157 -> **model is sharper**

## 3:30 left (945 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 941 | 66.4% | 63.4% | +0.030 | +0.002 to +0.058 | $+282.40 | PASSES |
| Lean (bet the side BTC is on now) | 945 | 70.4% | 71.0% | -0.006 | -0.034 to +0.022 | $-59.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 545 | 38.3% | 35.5% | +0.029 | -0.008 to +0.065 | $+155.54 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 115 | 56.5% | 51.9% | +0.046 | -0.043 to +0.135 | $+53.42 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1931 vs market 0.1940 -> **model is sharper**

## 3:00 left (951 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 948 | 65.1% | 62.5% | +0.026 | -0.001 to +0.052 | $+244.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 949 | 75.4% | 74.2% | +0.013 | -0.014 to +0.039 | $+119.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 584 | 35.1% | 31.2% | +0.039 | +0.006 to +0.071 | $+226.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 52 | 88.5% | 71.8% | +0.166 | +0.077 to +0.255 | $+86.47 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1695 vs market 0.1736 -> **model is sharper**

## 2:00 left (956 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 905 | 61.3% | 58.9% | +0.025 | +0.001 to +0.048 | $+222.31 | PASSES |
| Lean (bet the side BTC is on now) | 890 | 82.5% | 79.9% | +0.025 | +0.002 to +0.049 | $+226.36 | PASSES |
| Edge (model beats the ask by 3c+) | 705 | 23.0% | 21.1% | +0.019 | -0.006 to +0.043 | $+132.25 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 28 | 92.9% | 73.8% | +0.190 | +0.094 to +0.287 | $+53.23 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1269 -> **market is sharper**

## 1:00 left (943 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 712 | 49.2% | 47.8% | +0.013 | -0.010 to +0.037 | $+95.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 603 | 85.6% | 81.7% | +0.039 | +0.012 to +0.067 | $+235.55 | PASSES |
| Edge (model beats the ask by 3c+) | 835 | 15.3% | 12.1% | +0.032 | +0.014 to +0.051 | $+271.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0878 vs market 0.0952 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=997, bias $-0.04, sd $0.52 (set BASIS_SD near 1)
- spot at open: n=997, bias $-4.22, sd $21.04 (set BASIS_SD near 21)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1160 | 592 | 55% | 57% |
| 60%-70% | 1060 | 634 | 65% | 70% |
| 70%-80% | 892 | 581 | 75% | 80% |
| 80%-90% | 1602 | 708 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 949 | 4545 | 0.1593 | 0.163 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 997 (949 with decision logging, v16+)
- Markets with a signal: 379
- Alerts attempted: 170 · delivered: 165 · delivery failed: 5
- Simulated fills (quote available, size not verified): 45
- Expired alerts: 120 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 150 markets, would have won 100, +88.68 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 78 markets, would have won 59, +180.92 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 10 markets, would have won 7, +9.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 150/165 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 978 · valid comparisons: 929
- Missing/untrusted: 20 sampling gaps (>6s hole or <20 samples), 29 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-3.22, typical gap $4.11, worst $20.80
- Coinbase would have named the wrong winner: 34/929 (3.7%)
- Rounds settling within $10 of the target: 150, wrong winner 33 (22%)
- Rounds settling within $25 of the target: 365, wrong winner 34 (9%)
- Rounds settling within $50 of the target: 580, wrong winner 34 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 164 (goal: 300)
- Simulated paper trades: 45 · no-trade (expired/unconfirmed): 119
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 24/45 = 53% vs break-even 49.1% (price paid + fee)
- Paper P&L after fees: +48.13 at $10 a trade · max drawdown: -60.71

## Ticket speed (measured, not assumed)

- Tickets: 170
- Coinbase trade -> we received it: median 1027 ms (worst 6396)
- Coinbase request round trip: median 14 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 70 ms (worst 240)
- Decision -> Discord accepted: median 1547 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 60/164 | 104 | 0 | +121.08 |
| 10s | 58/164 | 106 | 0 | +91.72 |
| 20s | 51/164 | 113 | 0 | +91.51 |
| 30s | 45/164 | 119 | 0 | +48.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 89 · loops: 146805 · loops over 5s: 15 (0.01%)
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
