---
polybot_auto: true
updated: 2026-12-07 08:46 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-07 08:35 UTC | 15896 checkpoints logged | 15306 graded | 3236 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3188 settled rounds observed · 488 alerts (481 delivered) · **126 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 88/3049 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 256
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 3188 rounds -> model sharper
3. **Simulated profit after fees:** -180.91 on 126 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 126 trades at the live 0.11 coefficient -191.67 · zero fee -112.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 218/481 · 10s 205/481 · 20s 174/481 · 30s 126/481
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 301 runs, stalls over 5s 23/496577 loops, longest BTC price gap 21.8s · checks with no market quote 476/15624 (book fallback used 5965) · bad close samples 64 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 126/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 126/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 289/480 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 126 tickets at every delay (right 52/126): 5s -196.87 · 10s -202.07 · 20s -186.77 · 30s -180.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 92, of which right 63/92. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2927 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2890 | 66.9% | 65.4% | +0.015 | -0.002 to +0.032 | $+433.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 2893 | 68.0% | 67.6% | +0.004 | -0.013 to +0.021 | $+115.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1501 | 45.6% | 38.8% | +0.067 | +0.045 to +0.090 | $+1009.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 620 | 62.9% | 50.7% | +0.122 | +0.084 to +0.160 | $+757.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2104 -> **model is sharper**

## 3:30 left (3090 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3042 | 66.1% | 64.4% | +0.017 | +0.002 to +0.032 | $+522.06 | PASSES |
| Lean (bet the side BTC is on now) | 3048 | 72.6% | 71.7% | +0.009 | -0.006 to +0.025 | $+280.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1780 | 37.9% | 33.3% | +0.046 | +0.026 to +0.065 | $+815.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 343 | 62.4% | 51.3% | +0.111 | +0.061 to +0.161 | $+380.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1834 vs market 0.1874 -> **model is sharper**

## 3:00 left (3114 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3052 | 67.3% | 64.0% | +0.033 | +0.018 to +0.047 | $+997.61 | PASSES |
| Lean (bet the side BTC is on now) | 3056 | 75.9% | 75.4% | +0.005 | -0.009 to +0.020 | $+166.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1980 | 31.8% | 28.4% | +0.034 | +0.016 to +0.051 | $+666.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 128 | 87.5% | 72.1% | +0.154 | +0.095 to +0.212 | $+196.68 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1642 vs market 0.1664 -> **model is sharper**

## 2:00 left (3110 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2867 | 60.8% | 59.3% | +0.014 | +0.001 to +0.027 | $+410.03 | PASSES |
| Lean (bet the side BTC is on now) | 2810 | 82.0% | 80.3% | +0.017 | +0.004 to +0.031 | $+485.07 | PASSES |
| Edge (model beats the ask by 3c+) | 2345 | 20.8% | 19.4% | +0.014 | +0.001 to +0.027 | $+330.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 88.9% | 72.6% | +0.163 | +0.093 to +0.232 | $+131.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1284 vs market 0.1281 -> **market is sharper**

## 1:00 left (3065 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2239 | 49.2% | 45.9% | +0.033 | +0.020 to +0.046 | $+738.75 | PASSES |
| Lean (bet the side BTC is on now) | 1832 | 86.5% | 81.5% | +0.051 | +0.035 to +0.066 | $+927.99 | PASSES |
| Edge (model beats the ask by 3c+) | 2701 | 14.7% | 11.7% | +0.030 | +0.020 to +0.039 | $+800.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0824 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3205, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3204, bias $-4.72, sd $38.37 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3736 | 1890 | 55% | 57% |
| 60%-70% | 3351 | 2028 | 65% | 71% |
| 70%-80% | 2765 | 1839 | 75% | 82% |
| 80%-90% | 5443 | 2417 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3188 | 15126 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3236 (3188 with decision logging, v16+)
- Markets with a signal: 1062
- Alerts attempted: 488 · delivered: 481 · delivery failed: 7
- Simulated fills (quote available, size not verified): 126
- Expired alerts: 355 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 418 markets, would have won 283, +352.10 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 212 markets, would have won 168, +571.17 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 441/481 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3305 · valid comparisons: 3049
- Missing/untrusted: 64 sampling gaps (>6s hole or <20 samples), 160 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.24, typical gap $8.56, worst $359.05
- Coinbase would have named the wrong winner: 88/3049 (2.9%)
- Rounds settling within $10 of the target: 324, wrong winner 82 (25%)
- Rounds settling within $25 of the target: 811, wrong winner 88 (11%)
- Rounds settling within $50 of the target: 1419, wrong winner 88 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 480 (goal: 300)
- Simulated paper trades: 126 · no-trade (expired/unconfirmed): 354
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 52/126 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -180.91 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 488
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 218/480 | 262 | 0 | +165.11 |
| 10s | 205/480 | 275 | 0 | +128.32 |
| 20s | 174/480 | 306 | 0 | -24.41 |
| 30s | 126/480 | 354 | 0 | -180.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 301 · loops: 496577 · loops over 5s: 23 (0.00%)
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
