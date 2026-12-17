---
polybot_auto: true
updated: 2026-12-17 00:41 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-17 00:05 UTC | 28375 checkpoints logged | 27062 graded | 5774 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5726 settled rounds observed · 797 alerts (781 delivered) · **206 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5468 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 520
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5726 rounds -> model sharper
3. **Simulated profit after fees:** -125.94 on 206 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.24 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 206 trades at the live 0.11 coefficient -143.68 · zero fee -13.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 386/781 · 10s 352/781 · 20s 299/781 · 30s 206/781
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 545 runs, stalls over 5s 53/899101 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28103 (book fallback used 10708) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 206/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 206/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 480/780 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 206 tickets at every delay (right 91/206): 5s -195.31 · 10s -201.48 · 20s -195.07 · 30s -125.94. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 180, of which right 126/180. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5164 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5124 | 66.0% | 65.7% | +0.003 | -0.010 to +0.016 | $+154.38 | NO EDGE |
| Lean (bet the side BTC is on now) | 5127 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-15.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2529 | 44.3% | 37.8% | +0.065 | +0.048 to +0.083 | $+1653.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 960 | 64.1% | 50.6% | +0.135 | +0.105 to +0.164 | $+1291.27 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (5430 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5377 | 65.9% | 64.5% | +0.014 | +0.003 to +0.026 | $+763.34 | PASSES |
| Lean (bet the side BTC is on now) | 5383 | 72.6% | 72.0% | +0.006 | -0.006 to +0.017 | $+317.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3075 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1381.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 578 | 63.0% | 51.2% | +0.118 | +0.080 to +0.156 | $+682.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5482 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5402 | 66.1% | 63.5% | +0.026 | +0.015 to +0.037 | $+1392.99 | PASSES |
| Lean (bet the side BTC is on now) | 5409 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+285.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3443 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1370.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 197 | 84.3% | 72.1% | +0.122 | +0.070 to +0.173 | $+239.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1687 -> **model is sharper**

## 2:00 left (5518 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5146 | 62.0% | 59.8% | +0.022 | +0.012 to +0.031 | $+1108.22 | PASSES |
| Lean (bet the side BTC is on now) | 5062 | 82.6% | 80.3% | +0.022 | +0.012 to +0.032 | $+1128.10 | PASSES |
| Edge (model beats the ask by 3c+) | 4124 | 21.2% | 19.3% | +0.019 | +0.009 to +0.029 | $+770.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 144 | 92.4% | 73.0% | +0.193 | +0.149 to +0.237 | $+278.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1276 -> **model is sharper**

## 1:00 left (5468 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4064 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1130.94 | PASSES |
| Lean (bet the side BTC is on now) | 3369 | 86.9% | 81.9% | +0.049 | +0.038 to +0.061 | $+1667.49 | PASSES |
| Edge (model beats the ask by 3c+) | 4819 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1453.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5740, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5739, bias $-2.79, sd $32.36 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6620 | 3374 | 55% | 57% |
| 60%-70% | 6122 | 3675 | 65% | 70% |
| 70%-80% | 4851 | 3272 | 75% | 83% |
| 80%-90% | 9458 | 4310 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5726 | 26882 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5774 (5726 with decision logging, v16+)
- Markets with a signal: 1715
- Alerts attempted: 797 · delivered: 781 · delivery failed: 16
- Simulated fills (quote available, size not verified): 206
- Expired alerts: 575 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 705 markets, would have won 484, +690.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 297 markets, would have won 240, +827.58 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 730/781 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5988 · valid comparisons: 5468
- Missing/untrusted: 114 sampling gaps (>6s hole or <20 samples), 368 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.33, worst $359.05
- Coinbase would have named the wrong winner: 124/5468 (2.3%)
- Rounds settling within $10 of the target: 613, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1503, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2659, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 780 (goal: 300)
- Simulated paper trades: 206 · no-trade (expired/unconfirmed): 574
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 91/206 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -125.94 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 797
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 386/780 | 394 | 0 | +601.09 |
| 10s | 352/780 | 428 | 0 | +532.54 |
| 20s | 299/780 | 481 | 0 | +246.64 |
| 30s | 206/780 | 574 | 0 | -125.94 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 545 · loops: 899101 · loops over 5s: 53 (0.01%)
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
