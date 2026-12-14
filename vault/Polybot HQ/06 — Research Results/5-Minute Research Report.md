---
polybot_auto: true
updated: 2026-12-14 15:32 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-14 15:08 UTC | 25340 checkpoints logged | 24036 graded | 5149 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5101 settled rounds observed · 740 alerts (726 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4878 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 451
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 5101 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 349/726 · 10s 320/726 · 20s 274/726 · 30s 192/726
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 485 runs, stalls over 5s 49/800115 loops, longest BTC price gap 21.8s · checks with no market quote 1192/25068 (book fallback used 9367) · bad close samples 102 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 443/725 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 157, of which right 107/157. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4554 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4514 | 66.0% | 65.5% | +0.004 | -0.009 to +0.018 | $+188.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 4517 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+45.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2256 | 45.0% | 38.2% | +0.068 | +0.050 to +0.087 | $+1538.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 874 | 63.5% | 50.6% | +0.129 | +0.098 to +0.160 | $+1126.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2103 -> **model is sharper**

## 3:30 left (4816 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4764 | 66.3% | 64.4% | +0.019 | +0.007 to +0.031 | $+906.53 | PASSES |
| Lean (bet the side BTC is on now) | 4770 | 72.5% | 71.8% | +0.007 | -0.006 to +0.019 | $+310.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2744 | 37.8% | 32.9% | +0.049 | +0.033 to +0.065 | $+1351.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 536 | 62.7% | 51.5% | +0.112 | +0.072 to +0.152 | $+601.27 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1883 -> **model is sharper**

## 3:00 left (4870 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4793 | 66.3% | 63.5% | +0.029 | +0.017 to +0.040 | $+1383.83 | PASSES |
| Lean (bet the side BTC is on now) | 4800 | 75.6% | 75.2% | +0.004 | -0.007 to +0.016 | $+213.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3066 | 32.5% | 28.2% | +0.042 | +0.028 to +0.056 | $+1299.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 181 | 84.0% | 72.2% | +0.118 | +0.064 to +0.172 | $+213.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1689 -> **model is sharper**

## 2:00 left (4918 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4578 | 61.6% | 59.4% | +0.023 | +0.012 to +0.033 | $+1036.07 | PASSES |
| Lean (bet the side BTC is on now) | 4502 | 82.7% | 80.2% | +0.025 | +0.014 to +0.035 | $+1103.38 | PASSES |
| Edge (model beats the ask by 3c+) | 3676 | 21.1% | 19.5% | +0.016 | +0.006 to +0.027 | $+591.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 92.1% | 73.1% | +0.190 | +0.143 to +0.238 | $+241.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1267 -> **market is sharper**

## 1:00 left (4878 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3626 | 49.5% | 46.6% | +0.030 | +0.020 to +0.040 | $+1073.50 | PASSES |
| Lean (bet the side BTC is on now) | 3000 | 86.9% | 81.7% | +0.053 | +0.041 to +0.065 | $+1580.09 | PASSES |
| Edge (model beats the ask by 3c+) | 4293 | 14.7% | 11.7% | +0.029 | +0.021 to +0.037 | $+1249.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5115, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5114, bias $-2.95, sd $33.16 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5894 | 3004 | 55% | 57% |
| 60%-70% | 5396 | 3253 | 65% | 70% |
| 70%-80% | 4301 | 2897 | 75% | 83% |
| 80%-90% | 8434 | 3838 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5101 | 23856 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5149 (5101 with decision logging, v16+)
- Markets with a signal: 1564
- Alerts attempted: 740 · delivered: 726 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 534 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 627 markets, would have won 426, +552.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 275 markets, would have won 221, +760.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 675/726 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5329 · valid comparisons: 4878
- Missing/untrusted: 102 sampling gaps (>6s hole or <20 samples), 311 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.96, typical gap $7.65, worst $359.05
- Coinbase would have named the wrong winner: 119/4878 (2.4%)
- Rounds settling within $10 of the target: 553, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1361, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2403, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 725 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 533
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 740
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 349/725 | 376 | 0 | +433.87 |
| 10s | 320/725 | 405 | 0 | +395.63 |
| 20s | 274/725 | 451 | 0 | +164.56 |
| 30s | 192/725 | 533 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 485 · loops: 800115 · loops over 5s: 49 (0.01%)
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
