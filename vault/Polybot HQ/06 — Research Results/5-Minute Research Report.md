---
polybot_auto: true
updated: 2026-12-13 13:41 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-13 13:31 UTC | 23927 checkpoints logged | 22684 graded | 4861 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4813 settled rounds observed · 710 alerts (697 delivered) · **185 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 112/4603 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 429
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 4813 rounds -> model sharper
3. **Simulated profit after fees:** -96.22 on 185 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.22 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 185 trades at the live 0.11 coefficient -112.05 · zero fee +3.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 326/697 · 10s 302/697 · 20s 258/697 · 30s 185/697
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 458 runs, stalls over 5s 44/755576 loops, longest BTC price gap 21.8s · checks with no market quote 1134/23655 (book fallback used 8814) · bad close samples 95 · undelivered alerts 13 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 185/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 185/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 427/696 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 185 tickets at every delay (right 83/185): 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 141, of which right 95/141. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4290 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4250 | 65.7% | 65.5% | +0.002 | -0.012 to +0.016 | $+93.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 4253 | 67.7% | 67.7% | +0.000 | -0.013 to +0.014 | $+12.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2139 | 45.2% | 38.2% | +0.070 | +0.051 to +0.088 | $+1489.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 839 | 63.4% | 50.5% | +0.129 | +0.097 to +0.161 | $+1079.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2115 -> **model is sharper**

## 3:30 left (4546 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4494 | 66.2% | 64.4% | +0.018 | +0.006 to +0.031 | $+827.84 | PASSES |
| Lean (bet the side BTC is on now) | 4500 | 72.5% | 71.8% | +0.007 | -0.005 to +0.020 | $+329.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2594 | 38.2% | 33.1% | +0.051 | +0.035 to +0.068 | $+1332.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 505 | 63.2% | 51.6% | +0.115 | +0.075 to +0.156 | $+582.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1883 -> **model is sharper**

## 3:00 left (4597 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4521 | 66.4% | 63.5% | +0.029 | +0.017 to +0.041 | $+1299.90 | PASSES |
| Lean (bet the side BTC is on now) | 4527 | 75.5% | 75.1% | +0.004 | -0.008 to +0.016 | $+188.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2904 | 32.5% | 28.3% | +0.042 | +0.028 to +0.057 | $+1231.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 173 | 85.0% | 72.0% | +0.130 | +0.076 to +0.184 | $+224.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1690 -> **model is sharper**

## 2:00 left (4646 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4316 | 61.7% | 59.4% | +0.023 | +0.012 to +0.033 | $+978.64 | PASSES |
| Lean (bet the side BTC is on now) | 4240 | 82.6% | 80.1% | +0.024 | +0.014 to +0.035 | $+1035.62 | PASSES |
| Edge (model beats the ask by 3c+) | 3471 | 21.2% | 19.6% | +0.016 | +0.005 to +0.027 | $+567.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 91.9% | 73.1% | +0.188 | +0.139 to +0.237 | $+231.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1271 -> **market is sharper**

## 1:00 left (4605 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3418 | 49.4% | 46.4% | +0.030 | +0.020 to +0.041 | $+1040.67 | PASSES |
| Lean (bet the side BTC is on now) | 2820 | 87.0% | 81.5% | +0.054 | +0.042 to +0.066 | $+1529.30 | PASSES |
| Edge (model beats the ask by 3c+) | 4053 | 14.6% | 11.8% | +0.028 | +0.020 to +0.036 | $+1141.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0877 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4827, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4826, bias $-3.16, sd $33.94 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5578 | 2845 | 55% | 57% |
| 60%-70% | 5069 | 3067 | 65% | 70% |
| 70%-80% | 4058 | 2733 | 75% | 83% |
| 80%-90% | 7968 | 3627 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4813 | 22504 | 0.1546 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4861 (4813 with decision logging, v16+)
- Markets with a signal: 1488
- Alerts attempted: 710 · delivered: 697 · delivery failed: 13
- Simulated fills (quote available, size not verified): 185
- Expired alerts: 512 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 591 markets, would have won 404, +540.21 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 264 markets, would have won 212, +730.76 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 648/697 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5032 · valid comparisons: 4603
- Missing/untrusted: 95 sampling gaps (>6s hole or <20 samples), 296 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.18, typical gap $7.79, worst $359.05
- Coinbase would have named the wrong winner: 112/4603 (2.4%)
- Rounds settling within $10 of the target: 512, wrong winner 106 (21%)
- Rounds settling within $25 of the target: 1267, wrong winner 112 (9%)
- Rounds settling within $50 of the target: 2232, wrong winner 112 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 696 (goal: 300)
- Simulated paper trades: 185 · no-trade (expired/unconfirmed): 511
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/185 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -96.22 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 710
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 326/696 | 370 | 0 | +387.10 |
| 10s | 302/696 | 394 | 0 | +368.83 |
| 20s | 258/696 | 438 | 0 | +139.31 |
| 30s | 185/696 | 511 | 0 | -96.22 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 458 · loops: 755576 · loops over 5s: 44 (0.01%)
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
