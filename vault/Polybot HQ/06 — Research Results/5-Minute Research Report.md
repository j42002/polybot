---
polybot_auto: true
updated: 2026-12-24 17:05 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-24 17:05 UTC | 38123 checkpoints logged | 34733 graded | 7745 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7697 settled rounds observed · 1044 alerts (1021 delivered) · **264 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7351 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 769
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1572 on 7697 rounds -> model sharper
3. **Simulated profit after fees:** -282.79 on 264 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.51 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 264 trades at the live 0.11 coefficient -305.40 · zero fee -139.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 506/1021 · 10s 441/1021 · 20s 361/1021 · 30s 264/1021
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 739 runs, stalls over 5s 73/1219140 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/37851 (book fallback used 13044) · bad close samples 168 · undelivered alerts 23 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 264/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 264/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 627/1020 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 264 tickets at every delay (right 110/264): 5s -374.22 · 10s -380.62 · 20s -370.74 · 30s -282.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 242, of which right 165/242. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6335 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6289 | 66.0% | 65.4% | +0.007 | -0.005 to +0.018 | $+415.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 6298 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+215.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3118 | 45.0% | 38.4% | +0.065 | +0.050 to +0.081 | $+2032.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1238 | 63.7% | 50.7% | +0.131 | +0.104 to +0.157 | $+1616.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (6727 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6666 | 66.0% | 64.3% | +0.017 | +0.007 to +0.028 | $+1142.98 | PASSES |
| Lean (bet the side BTC is on now) | 6679 | 72.6% | 71.8% | +0.008 | -0.002 to +0.019 | $+558.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3804 | 38.2% | 33.1% | +0.051 | +0.038 to +0.064 | $+1939.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 740 | 63.4% | 50.9% | +0.125 | +0.091 to +0.158 | $+922.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1886 -> **model is sharper**

## 3:00 left (6889 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6797 | 66.2% | 63.6% | +0.027 | +0.017 to +0.036 | $+1814.38 | PASSES |
| Lean (bet the side BTC is on now) | 6813 | 75.8% | 75.1% | +0.007 | -0.003 to +0.016 | $+458.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4271 | 32.1% | 28.3% | +0.038 | +0.027 to +0.050 | $+1639.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 249 | 85.5% | 72.2% | +0.134 | +0.090 to +0.178 | $+332.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1678 -> **model is sharper**

## 2:00 left (7427 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6963 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1789.07 | PASSES |
| Lean (bet the side BTC is on now) | 6869 | 82.3% | 79.9% | +0.024 | +0.016 to +0.033 | $+1667.38 | PASSES |
| Edge (model beats the ask by 3c+) | 5538 | 22.0% | 19.9% | +0.020 | +0.012 to +0.029 | $+1132.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1286 vs market 0.1292 -> **model is sharper**

## 1:00 left (7355 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5535 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1662.80 | PASSES |
| Lean (bet the side BTC is on now) | 4630 | 86.7% | 81.7% | +0.050 | +0.041 to +0.060 | $+2324.03 | PASSES |
| Edge (model beats the ask by 3c+) | 6472 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1864.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7711, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7709, bias $-1.48, sd $33.78 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8468 | 4343 | 55% | 57% |
| 60%-70% | 7699 | 4716 | 65% | 71% |
| 70%-80% | 6160 | 4213 | 75% | 83% |
| 80%-90% | 12395 | 5724 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7697 | 34553 | 0.1534 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7745 (7697 with decision logging, v16+)
- Markets with a signal: 2234
- Alerts attempted: 1044 · delivered: 1021 · delivery failed: 23
- Simulated fills (quote available, size not verified): 264
- Expired alerts: 757 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 898 markets, would have won 621, +870.85 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 393 markets, would have won 316, +1077.54 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 48 markets, would have won 38, +74.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 968/1021 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8120 · valid comparisons: 7351
- Missing/untrusted: 168 sampling gaps (>6s hole or <20 samples), 563 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.76, worst $559.71
- Coinbase would have named the wrong winner: 154/7351 (2.1%)
- Rounds settling within $10 of the target: 870, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2166, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3784, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1020 (goal: 300)
- Simulated paper trades: 264 · no-trade (expired/unconfirmed): 756
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 110/264 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -282.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1044
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 506/1020 | 514 | 0 | +577.71 |
| 10s | 441/1020 | 579 | 0 | +429.04 |
| 20s | 361/1020 | 659 | 0 | +47.07 |
| 30s | 264/1020 | 756 | 0 | -282.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 739 · loops: 1219140 · loops over 5s: 73 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
