---
polybot_auto: true
updated: 2026-12-12 02:26 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-12 02:25 UTC | 22048 checkpoints logged | 20913 graded | 4480 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4432 settled rounds observed · 656 alerts (646 delivered) · **164 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4237 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 388
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1582 on 4432 rounds -> model sharper
3. **Simulated profit after fees:** -156.55 on 164 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.76 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 164 trades at the live 0.11 coefficient -170.68 · zero fee -67.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 287/646 · 10s 266/646 · 20s 227/646 · 30s 164/646
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 421 runs, stalls over 5s 39/694542 loops, longest BTC price gap 21.8s · checks with no market quote 1021/21776 (book fallback used 8108) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 164/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 164/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 394/645 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 164 tickets at every delay (right 70/164): 5s -192.09 · 10s -199.88 · 20s -190.55 · 30s -156.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3945 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3905 | 65.8% | 65.5% | +0.004 | -0.011 to +0.018 | $+144.55 | NO EDGE |
| Lean (bet the side BTC is on now) | 3908 | 67.9% | 67.7% | +0.002 | -0.013 to +0.016 | $+66.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1986 | 44.9% | 38.0% | +0.069 | +0.049 to +0.088 | $+1366.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 779 | 63.3% | 50.5% | +0.127 | +0.094 to +0.161 | $+992.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2113 -> **model is sharper**

## 3:30 left (4195 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4143 | 66.3% | 64.3% | +0.020 | +0.006 to +0.033 | $+810.18 | PASSES |
| Lean (bet the side BTC is on now) | 4149 | 72.7% | 71.8% | +0.009 | -0.004 to +0.022 | $+367.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2408 | 38.0% | 32.8% | +0.053 | +0.036 to +0.069 | $+1264.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 471 | 63.1% | 51.4% | +0.117 | +0.075 to +0.159 | $+549.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1882 -> **model is sharper**

## 3:00 left (4244 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4171 | 66.8% | 63.5% | +0.033 | +0.021 to +0.046 | $+1396.77 | PASSES |
| Lean (bet the side BTC is on now) | 4175 | 75.9% | 75.3% | +0.006 | -0.007 to +0.018 | $+238.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2683 | 32.2% | 28.1% | +0.041 | +0.026 to +0.056 | $+1106.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1651 vs market 0.1681 -> **model is sharper**

## 2:00 left (4285 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3964 | 61.8% | 59.4% | +0.024 | +0.013 to +0.035 | $+940.25 | PASSES |
| Lean (bet the side BTC is on now) | 3893 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+931.16 | PASSES |
| Edge (model beats the ask by 3c+) | 3216 | 20.9% | 19.2% | +0.017 | +0.006 to +0.029 | $+555.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 90.5% | 73.0% | +0.175 | +0.118 to +0.232 | $+183.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1267 vs market 0.1265 -> **market is sharper**

## 1:00 left (4244 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3126 | 49.5% | 46.0% | +0.034 | +0.024 to +0.045 | $+1074.97 | PASSES |
| Lean (bet the side BTC is on now) | 2562 | 87.1% | 81.4% | +0.057 | +0.044 to +0.070 | $+1465.93 | PASSES |
| Edge (model beats the ask by 3c+) | 3744 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1080.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0793 vs market 0.0873 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4446, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4445, bias $-3.70, sd $35.10 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5117 | 2605 | 55% | 57% |
| 60%-70% | 4631 | 2804 | 65% | 71% |
| 70%-80% | 3746 | 2516 | 75% | 83% |
| 80%-90% | 7408 | 3353 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4432 | 20733 | 0.1539 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4480 (4432 with decision logging, v16+)
- Markets with a signal: 1379
- Alerts attempted: 656 · delivered: 646 · delivery failed: 10
- Simulated fills (quote available, size not verified): 164
- Expired alerts: 482 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 544 markets, would have won 371, +498.84 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 25 markets, would have won 18, +26.16 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 599/646 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4625 · valid comparisons: 4237
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 260 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.69, typical gap $7.88, worst $359.05
- Coinbase would have named the wrong winner: 97/4237 (2.3%)
- Rounds settling within $10 of the target: 435, wrong winner 91 (21%)
- Rounds settling within $25 of the target: 1082, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1946, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 645 (goal: 300)
- Simulated paper trades: 164 · no-trade (expired/unconfirmed): 481
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 70/164 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -156.55 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 656
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 287/645 | 358 | 0 | +310.62 |
| 10s | 266/645 | 379 | 0 | +259.40 |
| 20s | 227/645 | 418 | 0 | +76.29 |
| 30s | 164/645 | 481 | 0 | -156.55 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 421 · loops: 694542 · loops over 5s: 39 (0.01%)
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
