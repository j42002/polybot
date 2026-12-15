---
polybot_auto: true
updated: 2026-12-15 02:40 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-15 02:31 UTC | 25965 checkpoints logged | 24653 graded | 5277 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5229 settled rounds observed · 748 alerts (733 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4999 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 462
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 5229 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 351/733 · 10s 322/733 · 20s 276/733 · 30s 192/733
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 497 runs, stalls over 5s 50/819910 loops, longest BTC price gap 21.8s · checks with no market quote 1198/25693 (book fallback used 9633) · bad close samples 104 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 448/732 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 159, of which right 109/159. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4677 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4637 | 66.1% | 65.6% | +0.005 | -0.008 to +0.019 | $+247.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 4640 | 67.9% | 67.8% | +0.001 | -0.013 to +0.014 | $+25.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2307 | 44.8% | 38.1% | +0.067 | +0.049 to +0.085 | $+1537.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 886 | 63.5% | 50.7% | +0.129 | +0.098 to +0.160 | $+1142.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2101 -> **model is sharper**

## 3:30 left (4941 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4889 | 66.3% | 64.5% | +0.018 | +0.006 to +0.030 | $+879.25 | PASSES |
| Lean (bet the side BTC is on now) | 4895 | 72.5% | 71.9% | +0.006 | -0.006 to +0.018 | $+296.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2810 | 37.5% | 32.8% | +0.047 | +0.031 to +0.062 | $+1316.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 546 | 62.6% | 51.5% | +0.111 | +0.072 to +0.151 | $+607.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1880 -> **model is sharper**

## 3:00 left (4995 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4918 | 66.3% | 63.5% | +0.028 | +0.016 to +0.039 | $+1367.48 | PASSES |
| Lean (bet the side BTC is on now) | 4925 | 75.7% | 75.3% | +0.004 | -0.007 to +0.016 | $+209.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3137 | 32.4% | 28.1% | +0.042 | +0.029 to +0.056 | $+1331.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1691 -> **model is sharper**

## 2:00 left (5041 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4696 | 61.7% | 59.4% | +0.023 | +0.012 to +0.033 | $+1063.19 | PASSES |
| Lean (bet the side BTC is on now) | 4617 | 82.6% | 80.2% | +0.023 | +0.013 to +0.034 | $+1083.36 | PASSES |
| Edge (model beats the ask by 3c+) | 3760 | 21.2% | 19.4% | +0.018 | +0.007 to +0.028 | $+669.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 129 | 92.2% | 73.1% | +0.192 | +0.145 to +0.239 | $+247.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1273 -> **market is sharper**

## 1:00 left (4999 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3713 | 49.6% | 46.5% | +0.031 | +0.021 to +0.041 | $+1144.47 | PASSES |
| Lean (bet the side BTC is on now) | 3070 | 86.9% | 81.7% | +0.052 | +0.040 to +0.063 | $+1587.84 | PASSES |
| Edge (model beats the ask by 3c+) | 4398 | 14.7% | 11.7% | +0.029 | +0.022 to +0.037 | $+1295.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5243, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5242, bias $-2.87, sd $32.94 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6025 | 3071 | 55% | 57% |
| 60%-70% | 5535 | 3334 | 65% | 70% |
| 70%-80% | 4417 | 2971 | 75% | 83% |
| 80%-90% | 8665 | 3941 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5229 | 24473 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5277 (5229 with decision logging, v16+)
- Markets with a signal: 1589
- Alerts attempted: 748 · delivered: 733 · delivery failed: 15
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 541 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 641 markets, would have won 436, +569.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 280 markets, would have won 224, +762.49 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 682/733 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5461 · valid comparisons: 4999
- Missing/untrusted: 104 sampling gaps (>6s hole or <20 samples), 320 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.89, typical gap $7.58, worst $359.05
- Coinbase would have named the wrong winner: 119/4999 (2.4%)
- Rounds settling within $10 of the target: 563, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1387, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2453, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 732 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 540
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 748
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 351/732 | 381 | 0 | +463.75 |
| 10s | 322/732 | 410 | 0 | +425.51 |
| 20s | 276/732 | 456 | 0 | +194.44 |
| 30s | 192/732 | 540 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 497 · loops: 819910 · loops over 5s: 50 (0.01%)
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
