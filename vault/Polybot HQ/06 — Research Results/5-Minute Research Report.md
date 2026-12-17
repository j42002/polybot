---
polybot_auto: true
updated: 2026-12-17 01:55 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-17 01:02 UTC | 28425 checkpoints logged | 27111 graded | 5784 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5736 settled rounds observed · 798 alerts (782 delivered) · **206 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5477 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 522
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 5736 rounds -> model sharper
3. **Simulated profit after fees:** -125.94 on 206 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.24 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 206 trades at the live 0.11 coefficient -143.68 · zero fee -13.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 387/782 · 10s 353/782 · 20s 300/782 · 30s 206/782
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 546 runs, stalls over 5s 53/900751 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28153 (book fallback used 10723) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 206/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 206/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 480/781 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 206 tickets at every delay (right 91/206): 5s -195.31 · 10s -201.48 · 20s -195.07 · 30s -125.94. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 181, of which right 126/181. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5174 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5134 | 66.0% | 65.7% | +0.003 | -0.010 to +0.015 | $+141.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 5137 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-25.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2535 | 44.3% | 37.8% | +0.065 | +0.048 to +0.083 | $+1656.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 962 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1289.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (5440 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5387 | 65.9% | 64.5% | +0.014 | +0.002 to +0.025 | $+740.91 | PASSES |
| Lean (bet the side BTC is on now) | 5393 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+291.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3082 | 36.8% | 32.3% | +0.045 | +0.030 to +0.059 | $+1373.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 578 | 63.0% | 51.2% | +0.118 | +0.080 to +0.156 | $+682.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1882 -> **model is sharper**

## 3:00 left (5492 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5412 | 66.1% | 63.5% | +0.025 | +0.015 to +0.036 | $+1379.05 | PASSES |
| Lean (bet the side BTC is on now) | 5419 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+280.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3447 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1379.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 197 | 84.3% | 72.1% | +0.122 | +0.070 to +0.173 | $+239.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1688 -> **model is sharper**

## 2:00 left (5528 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5156 | 61.9% | 59.8% | +0.022 | +0.012 to +0.032 | $+1122.68 | PASSES |
| Lean (bet the side BTC is on now) | 5072 | 82.6% | 80.3% | +0.022 | +0.012 to +0.032 | $+1132.38 | PASSES |
| Edge (model beats the ask by 3c+) | 4131 | 21.2% | 19.4% | +0.019 | +0.009 to +0.029 | $+775.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 146 | 92.5% | 73.0% | +0.195 | +0.151 to +0.239 | $+284.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1277 -> **model is sharper**

## 1:00 left (5477 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4071 | 49.3% | 46.5% | +0.028 | +0.019 to +0.037 | $+1138.90 | PASSES |
| Lean (bet the side BTC is on now) | 3376 | 86.9% | 81.9% | +0.050 | +0.038 to +0.061 | $+1676.66 | PASSES |
| Edge (model beats the ask by 3c+) | 4827 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1458.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5750, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5749, bias $-2.76, sd $32.43 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6632 | 3379 | 55% | 57% |
| 60%-70% | 6130 | 3682 | 65% | 70% |
| 70%-80% | 4860 | 3279 | 75% | 83% |
| 80%-90% | 9478 | 4319 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5736 | 26931 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5784 (5736 with decision logging, v16+)
- Markets with a signal: 1719
- Alerts attempted: 798 · delivered: 782 · delivery failed: 16
- Simulated fills (quote available, size not verified): 206
- Expired alerts: 576 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 707 markets, would have won 486, +695.99 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 298 markets, would have won 241, +831.75 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 731/782 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5999 · valid comparisons: 5477
- Missing/untrusted: 114 sampling gaps (>6s hole or <20 samples), 370 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.32, worst $359.05
- Coinbase would have named the wrong winner: 124/5477 (2.3%)
- Rounds settling within $10 of the target: 613, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1503, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2664, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 781 (goal: 300)
- Simulated paper trades: 206 · no-trade (expired/unconfirmed): 575
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 91/206 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -125.94 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 798
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 387/781 | 394 | 0 | +590.63 |
| 10s | 353/781 | 428 | 0 | +522.08 |
| 20s | 300/781 | 481 | 0 | +236.18 |
| 30s | 206/781 | 575 | 0 | -125.94 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 546 · loops: 900751 · loops over 5s: 53 (0.01%)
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
