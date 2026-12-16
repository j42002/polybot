---
polybot_auto: true
updated: 2026-12-16 23:09 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-16 23:08 UTC | 28321 checkpoints logged | 27010 graded | 5763 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5715 settled rounds observed · 795 alerts (779 delivered) · **206 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5457 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 520
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 5715 rounds -> model sharper
3. **Simulated profit after fees:** -125.94 on 206 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.24 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 206 trades at the live 0.11 coefficient -143.68 · zero fee -13.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 386/779 · 10s 352/779 · 20s 299/779 · 30s 206/779
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 544 runs, stalls over 5s 53/897451 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28049 (book fallback used 10693) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 206/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 206/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 478/777 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 206 tickets at every delay (right 91/206): 5s -195.31 · 10s -201.48 · 20s -195.07 · 30s -125.94. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 180, of which right 126/180. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5153 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5113 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+156.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 5116 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-20.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2522 | 44.3% | 37.8% | +0.065 | +0.048 to +0.083 | $+1643.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 955 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1277.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (5419 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5366 | 65.9% | 64.5% | +0.014 | +0.002 to +0.025 | $+745.46 | PASSES |
| Lean (bet the side BTC is on now) | 5372 | 72.6% | 72.0% | +0.006 | -0.005 to +0.018 | $+328.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3070 | 36.9% | 32.3% | +0.045 | +0.030 to +0.060 | $+1392.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 578 | 63.0% | 51.2% | +0.118 | +0.080 to +0.156 | $+682.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5472 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5392 | 66.1% | 63.5% | +0.026 | +0.015 to +0.037 | $+1391.85 | PASSES |
| Lean (bet the side BTC is on now) | 5399 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+285.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3435 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1363.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 196 | 84.2% | 72.1% | +0.120 | +0.069 to +0.172 | $+236.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1687 -> **model is sharper**

## 2:00 left (5508 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5137 | 61.9% | 59.8% | +0.021 | +0.012 to +0.031 | $+1096.53 | PASSES |
| Lean (bet the side BTC is on now) | 5053 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1127.00 | PASSES |
| Edge (model beats the ask by 3c+) | 4116 | 21.2% | 19.3% | +0.019 | +0.009 to +0.029 | $+766.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 144 | 92.4% | 73.0% | +0.193 | +0.149 to +0.237 | $+278.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1277 -> **market is sharper**

## 1:00 left (5458 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4057 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1127.79 | PASSES |
| Lean (bet the side BTC is on now) | 3364 | 86.9% | 81.9% | +0.049 | +0.038 to +0.061 | $+1659.99 | PASSES |
| Edge (model beats the ask by 3c+) | 4809 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1451.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5729, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5728, bias $-2.81, sd $32.38 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6612 | 3370 | 55% | 58% |
| 60%-70% | 6110 | 3668 | 65% | 70% |
| 70%-80% | 4840 | 3267 | 75% | 83% |
| 80%-90% | 9437 | 4301 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5715 | 26830 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5763 (5715 with decision logging, v16+)
- Markets with a signal: 1710
- Alerts attempted: 795 · delivered: 779 · delivery failed: 16
- Simulated fills (quote available, size not verified): 206
- Expired alerts: 573 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 704 markets, would have won 483, +686.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 295 markets, would have won 238, +817.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 728/779 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5977 · valid comparisons: 5457
- Missing/untrusted: 114 sampling gaps (>6s hole or <20 samples), 368 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.78, typical gap $7.33, worst $359.05
- Coinbase would have named the wrong winner: 124/5457 (2.3%)
- Rounds settling within $10 of the target: 612, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1500, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2654, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 777 (goal: 300)
- Simulated paper trades: 206 · no-trade (expired/unconfirmed): 571
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 91/206 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -125.94 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 795
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 386/777 | 391 | 0 | +601.09 |
| 10s | 352/777 | 425 | 0 | +532.54 |
| 20s | 299/777 | 478 | 0 | +246.64 |
| 30s | 206/777 | 571 | 0 | -125.94 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 544 · loops: 897451 · loops over 5s: 53 (0.01%)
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
