---
polybot_auto: true
updated: 2026-12-26 20:30 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-26 20:30 UTC | 40942 checkpoints logged | 37147 graded | 8321 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8273 settled rounds observed · 1117 alerts (1089 delivered) · **277 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 163/7898 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 815
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8273 rounds -> model sharper
3. **Simulated profit after fees:** -300.76 on 277 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 277 trades at the live 0.11 coefficient -324.26 · zero fee -152.22. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 546/1089 · 10s 477/1089 · 20s 378/1089 · 30s 277/1089
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 793 runs, stalls over 5s 84/1308212 loops, longest BTC price gap 1162.7s · checks with no market quote 3685/40670 (book fallback used 13984) · bad close samples 178 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 277/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 277/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 670/1088 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 277 tickets at every delay (right 116/277): 5s -389.30 · 10s -395.68 · 20s -388.74 · 30s -300.76. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 269, of which right 183/269. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6763 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6716 | 66.1% | 65.3% | +0.007 | -0.003 to +0.018 | $+501.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 6726 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+279.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3318 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2161.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1315 | 64.0% | 50.7% | +0.132 | +0.107 to +0.158 | $+1737.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (7177 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7115 | 65.9% | 64.3% | +0.017 | +0.007 to +0.027 | $+1192.71 | PASSES |
| Lean (bet the side BTC is on now) | 7129 | 72.6% | 71.8% | +0.009 | -0.001 to +0.019 | $+630.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4046 | 38.2% | 33.2% | +0.050 | +0.037 to +0.063 | $+2016.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 802 | 63.0% | 50.8% | +0.121 | +0.089 to +0.154 | $+974.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7356 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7263 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1909.08 | PASSES |
| Lean (bet the side BTC is on now) | 7279 | 75.8% | 75.0% | +0.008 | -0.002 to +0.017 | $+560.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4528 | 32.1% | 28.3% | +0.037 | +0.026 to +0.049 | $+1694.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 261 | 85.8% | 72.2% | +0.136 | +0.093 to +0.179 | $+355.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (7948 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7464 | 62.0% | 59.5% | +0.025 | +0.017 to +0.033 | $+1865.60 | PASSES |
| Lean (bet the side BTC is on now) | 7360 | 82.0% | 79.8% | +0.022 | +0.014 to +0.031 | $+1643.72 | PASSES |
| Edge (model beats the ask by 3c+) | 5914 | 22.3% | 20.0% | +0.022 | +0.014 to +0.031 | $+1323.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 230 | 90.4% | 72.2% | +0.182 | +0.144 to +0.220 | $+418.29 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1303 -> **model is sharper**

## 1:00 left (7903 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5979 | 50.2% | 47.2% | +0.030 | +0.022 to +0.038 | $+1785.19 | PASSES |
| Lean (bet the side BTC is on now) | 5003 | 86.7% | 81.8% | +0.049 | +0.040 to +0.059 | $+2472.10 | PASSES |
| Edge (model beats the ask by 3c+) | 6951 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1884.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8287, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8285, bias $-1.46, sd $32.91 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9105 | 4659 | 55% | 57% |
| 60%-70% | 8248 | 5050 | 65% | 71% |
| 70%-80% | 6574 | 4508 | 75% | 83% |
| 80%-90% | 13209 | 6125 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8273 | 36967 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8321 (8273 with decision logging, v16+)
- Markets with a signal: 2391
- Alerts attempted: 1117 · delivered: 1089 · delivery failed: 28
- Simulated fills (quote available, size not verified): 277
- Expired alerts: 812 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 955 markets, would have won 660, +931.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 422 markets, would have won 338, +1142.86 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 8 markets, would have won 3, -11.88 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1034/1089 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8713 · valid comparisons: 7898
- Missing/untrusted: 178 sampling gaps (>6s hole or <20 samples), 599 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.74, typical gap $15.23, worst $559.71
- Coinbase would have named the wrong winner: 163/7898 (2.1%)
- Rounds settling within $10 of the target: 967, wrong winner 152 (16%)
- Rounds settling within $25 of the target: 2367, wrong winner 159 (7%)
- Rounds settling within $50 of the target: 4121, wrong winner 159 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1088 (goal: 300)
- Simulated paper trades: 277 · no-trade (expired/unconfirmed): 811
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 116/277 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -300.76 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1117
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 546/1088 | 542 | 0 | +631.55 |
| 10s | 477/1088 | 611 | 0 | +456.75 |
| 20s | 378/1088 | 710 | 0 | +15.63 |
| 30s | 277/1088 | 811 | 0 | -300.76 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 793 · loops: 1308212 · loops over 5s: 84 (0.01%)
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
