---
polybot_auto: true
updated: 2026-12-14 04:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-14 04:42 UTC | 24763 checkpoints logged | 23470 graded | 5030 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4982 settled rounds observed · 728 alerts (714 delivered) · **189 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 115/4765 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 443
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1586 on 4982 rounds -> model sharper
3. **Simulated profit after fees:** -94.41 on 189 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.18 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 189 trades at the live 0.11 coefficient -110.61 · zero fee +8.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 339/714 · 10s 313/714 · 20s 268/714 · 30s 189/714
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 474 runs, stalls over 5s 47/781969 loops, longest BTC price gap 21.8s · checks with no market quote 1179/24491 (book fallback used 9118) · bad close samples 99 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 189/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 189/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 436/713 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 189 tickets at every delay (right 85/189): 5s -150.74 · 10s -156.87 · 20s -150.33 · 30s -94.41. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 150, of which right 101/150. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4441 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4401 | 65.8% | 65.4% | +0.004 | -0.010 to +0.017 | $+154.15 | NO EDGE |
| Lean (bet the side BTC is on now) | 4404 | 67.7% | 67.7% | +0.000 | -0.013 to +0.014 | $+16.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2210 | 45.0% | 38.2% | +0.068 | +0.050 to +0.087 | $+1511.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 860 | 63.4% | 50.6% | +0.128 | +0.096 to +0.159 | $+1099.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2114 -> **model is sharper**

## 3:30 left (4702 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4650 | 66.3% | 64.3% | +0.020 | +0.007 to +0.032 | $+906.84 | PASSES |
| Lean (bet the side BTC is on now) | 4656 | 72.5% | 71.7% | +0.008 | -0.005 to +0.020 | $+363.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2682 | 38.2% | 33.0% | +0.052 | +0.036 to +0.068 | $+1384.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 526 | 63.1% | 51.5% | +0.116 | +0.076 to +0.156 | $+610.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1886 -> **model is sharper**

## 3:00 left (4757 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4680 | 66.4% | 63.4% | +0.030 | +0.018 to +0.042 | $+1396.42 | PASSES |
| Lean (bet the side BTC is on now) | 4687 | 75.7% | 75.1% | +0.006 | -0.006 to +0.017 | $+259.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2997 | 32.7% | 28.3% | +0.044 | +0.030 to +0.058 | $+1314.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 178 | 84.3% | 72.1% | +0.122 | +0.068 to +0.176 | $+216.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1692 -> **model is sharper**

## 2:00 left (4805 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4473 | 61.7% | 59.4% | +0.023 | +0.012 to +0.033 | $+1011.06 | PASSES |
| Lean (bet the side BTC is on now) | 4397 | 82.7% | 80.2% | +0.025 | +0.015 to +0.036 | $+1117.28 | PASSES |
| Edge (model beats the ask by 3c+) | 3585 | 21.1% | 19.5% | +0.016 | +0.005 to +0.026 | $+563.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 125 | 92.0% | 73.0% | +0.190 | +0.141 to +0.238 | $+236.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1267 -> **market is sharper**

## 1:00 left (4765 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3543 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1058.35 | PASSES |
| Lean (bet the side BTC is on now) | 2932 | 86.9% | 81.6% | +0.053 | +0.041 to +0.065 | $+1551.77 | PASSES |
| Edge (model beats the ask by 3c+) | 4191 | 14.6% | 11.7% | +0.029 | +0.021 to +0.036 | $+1199.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4996, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=4995, bias $-3.06, sd $33.46 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5785 | 2944 | 55% | 57% |
| 60%-70% | 5250 | 3176 | 65% | 71% |
| 70%-80% | 4205 | 2831 | 75% | 83% |
| 80%-90% | 8219 | 3748 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4982 | 23290 | 0.1546 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5030 (4982 with decision logging, v16+)
- Markets with a signal: 1535
- Alerts attempted: 728 · delivered: 714 · delivery failed: 14
- Simulated fills (quote available, size not verified): 189
- Expired alerts: 525 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 611 markets, would have won 416, +544.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 274 markets, would have won 220, +758.12 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 663/714 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5208 · valid comparisons: 4765
- Missing/untrusted: 99 sampling gaps (>6s hole or <20 samples), 306 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.05, typical gap $7.71, worst $359.05
- Coinbase would have named the wrong winner: 115/4765 (2.4%)
- Rounds settling within $10 of the target: 533, wrong winner 109 (20%)
- Rounds settling within $25 of the target: 1326, wrong winner 115 (9%)
- Rounds settling within $50 of the target: 2340, wrong winner 115 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 713 (goal: 300)
- Simulated paper trades: 189 · no-trade (expired/unconfirmed): 524
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/189 = 45% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -94.41 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 728
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 339/713 | 374 | 0 | +424.47 |
| 10s | 313/713 | 400 | 0 | +403.94 |
| 20s | 268/713 | 445 | 0 | +184.70 |
| 30s | 189/713 | 524 | 0 | -94.41 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 474 · loops: 781969 · loops over 5s: 47 (0.01%)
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
