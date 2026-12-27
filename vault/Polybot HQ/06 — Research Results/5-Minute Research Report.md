---
polybot_auto: true
updated: 2026-12-27 03:10 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-27 03:09 UTC | 41305 checkpoints logged | 37417 graded | 8394 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8346 settled rounds observed · 1124 alerts (1096 delivered) · **281 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 166/7968 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 822
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1576 on 8346 rounds -> model sharper
3. **Simulated profit after fees:** -279.62 on 281 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.39 to +0.40
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 281 trades at the live 0.11 coefficient -303.48 · zero fee -128.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 552/1096 · 10s 482/1096 · 20s 383/1096 · 30s 281/1096
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 800 runs, stalls over 5s 84/1319762 loops, longest BTC price gap 1162.7s · checks with no market quote 3777/41033 (book fallback used 14022) · bad close samples 179 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 281/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 281/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 673/1095 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 281 tickets at every delay (right 118/281): 5s -378.54 · 10s -384.92 · 20s -367.39 · 30s -279.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 271, of which right 184/271. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6800 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6753 | 66.0% | 65.3% | +0.007 | -0.004 to +0.017 | $+442.44 | NO EDGE |
| Lean (bet the side BTC is on now) | 6763 | 67.9% | 67.5% | +0.003 | -0.008 to +0.014 | $+211.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3337 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2162.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1324 | 63.8% | 50.7% | +0.131 | +0.106 to +0.156 | $+1733.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7222 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7159 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1219.82 | PASSES |
| Lean (bet the side BTC is on now) | 7174 | 72.6% | 71.7% | +0.008 | -0.002 to +0.018 | $+607.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4071 | 38.2% | 33.3% | +0.050 | +0.037 to +0.063 | $+2015.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 810 | 62.8% | 50.8% | +0.120 | +0.088 to +0.153 | $+973.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (7403 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7310 | 66.0% | 63.4% | +0.026 | +0.017 to +0.035 | $+1896.33 | PASSES |
| Lean (bet the side BTC is on now) | 7326 | 75.7% | 75.0% | +0.007 | -0.002 to +0.017 | $+521.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4559 | 32.1% | 28.4% | +0.037 | +0.026 to +0.049 | $+1707.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 265 | 85.3% | 72.1% | +0.131 | +0.089 to +0.174 | $+348.18 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1686 -> **model is sharper**

## 2:00 left (8019 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7532 | 62.0% | 59.5% | +0.025 | +0.017 to +0.033 | $+1887.75 | PASSES |
| Lean (bet the side BTC is on now) | 7427 | 81.9% | 79.7% | +0.021 | +0.013 to +0.030 | $+1589.08 | PASSES |
| Edge (model beats the ask by 3c+) | 5959 | 22.3% | 20.1% | +0.022 | +0.014 to +0.031 | $+1327.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 233 | 90.1% | 72.3% | +0.178 | +0.140 to +0.217 | $+414.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1302 vs market 0.1308 -> **model is sharper**

## 1:00 left (7973 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6039 | 50.3% | 47.3% | +0.030 | +0.023 to +0.038 | $+1833.30 | PASSES |
| Lean (bet the side BTC is on now) | 5057 | 86.8% | 81.7% | +0.050 | +0.041 to +0.059 | $+2533.69 | PASSES |
| Edge (model beats the ask by 3c+) | 7012 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1887.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0833 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8360, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8358, bias $-1.44, sd $32.78 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9182 | 4698 | 55% | 57% |
| 60%-70% | 8317 | 5089 | 65% | 71% |
| 70%-80% | 6625 | 4542 | 75% | 83% |
| 80%-90% | 13282 | 6167 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8346 | 37237 | 0.154 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8394 (8346 with decision logging, v16+)
- Markets with a signal: 2411
- Alerts attempted: 1124 · delivered: 1096 · delivery failed: 28
- Simulated fills (quote available, size not verified): 281
- Expired alerts: 815 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 965 markets, would have won 666, +928.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 425 markets, would have won 339, +1137.57 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1041/1096 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8790 · valid comparisons: 7968
- Missing/untrusted: 179 sampling gaps (>6s hole or <20 samples), 605 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.71, typical gap $15.16, worst $559.71
- Coinbase would have named the wrong winner: 166/7968 (2.1%)
- Rounds settling within $10 of the target: 986, wrong winner 155 (16%)
- Rounds settling within $25 of the target: 2408, wrong winner 162 (7%)
- Rounds settling within $50 of the target: 4176, wrong winner 162 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1095 (goal: 300)
- Simulated paper trades: 281 · no-trade (expired/unconfirmed): 814
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/281 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -279.62 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1124
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 552/1095 | 543 | 0 | +646.40 |
| 10s | 482/1095 | 613 | 0 | +457.17 |
| 20s | 383/1095 | 712 | 0 | +26.64 |
| 30s | 281/1095 | 814 | 0 | -279.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 800 · loops: 1319762 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
