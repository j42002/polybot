---
polybot_auto: true
updated: 2026-12-27 06:12 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-27 06:00 UTC | 41462 checkpoints logged | 37504 graded | 8426 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8378 settled rounds observed · 1126 alerts (1098 delivered) · **282 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/7998 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 825
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1576 on 8378 rounds -> model sharper
3. **Simulated profit after fees:** -290.09 on 282 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.42 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 282 trades at the live 0.11 coefficient -314.02 · zero fee -138.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 554/1098 · 10s 484/1098 · 20s 384/1098 · 30s 282/1098
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 803 runs, stalls over 5s 84/1324712 loops, longest BTC price gap 1162.7s · checks with no market quote 3844/41190 (book fallback used 14034) · bad close samples 180 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 282/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 282/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 673/1096 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 282 tickets at every delay (right 118/282): 5s -388.91 · 10s -395.29 · 20s -377.86 · 30s -290.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 271, of which right 184/271. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6808 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6761 | 66.0% | 65.3% | +0.007 | -0.004 to +0.017 | $+444.76 | NO EDGE |
| Lean (bet the side BTC is on now) | 6771 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+211.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3339 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2161.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1325 | 63.8% | 50.7% | +0.131 | +0.106 to +0.156 | $+1736.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2101 -> **model is sharper**

## 3:30 left (7232 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7169 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1209.86 | PASSES |
| Lean (bet the side BTC is on now) | 7184 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+588.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4077 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+1984.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 813 | 62.6% | 50.9% | +0.118 | +0.085 to +0.150 | $+955.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7416 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7323 | 66.1% | 63.4% | +0.026 | +0.017 to +0.036 | $+1920.23 | PASSES |
| Lean (bet the side BTC is on now) | 7339 | 75.7% | 74.9% | +0.007 | -0.002 to +0.017 | $+529.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4567 | 32.2% | 28.4% | +0.037 | +0.026 to +0.049 | $+1712.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 266 | 85.3% | 72.1% | +0.132 | +0.090 to +0.175 | $+352.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1665 vs market 0.1688 -> **model is sharper**

## 2:00 left (8045 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7558 | 62.0% | 59.5% | +0.025 | +0.017 to +0.033 | $+1875.93 | PASSES |
| Lean (bet the side BTC is on now) | 7453 | 81.8% | 79.7% | +0.021 | +0.013 to +0.029 | $+1563.18 | PASSES |
| Edge (model beats the ask by 3c+) | 5982 | 22.3% | 20.1% | +0.022 | +0.013 to +0.030 | $+1313.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 89.8% | 72.3% | +0.175 | +0.136 to +0.214 | $+413.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1305 vs market 0.1309 -> **model is sharper**

## 1:00 left (8003 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6068 | 50.4% | 47.3% | +0.030 | +0.023 to +0.038 | $+1849.58 | PASSES |
| Lean (bet the side BTC is on now) | 5085 | 86.8% | 81.7% | +0.050 | +0.041 to +0.059 | $+2553.81 | PASSES |
| Edge (model beats the ask by 3c+) | 7041 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1900.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8392, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8390, bias $-1.42, sd $32.72 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9204 | 4710 | 55% | 57% |
| 60%-70% | 8341 | 5106 | 65% | 71% |
| 70%-80% | 6644 | 4558 | 75% | 83% |
| 80%-90% | 13304 | 6184 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8378 | 37324 | 0.1541 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8426 (8378 with decision logging, v16+)
- Markets with a signal: 2417
- Alerts attempted: 1126 · delivered: 1098 · delivery failed: 28
- Simulated fills (quote available, size not verified): 282
- Expired alerts: 816 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 969 markets, would have won 668, +922.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 427 markets, would have won 341, +1145.21 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1043/1098 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8823 · valid comparisons: 7998
- Missing/untrusted: 180 sampling gaps (>6s hole or <20 samples), 607 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.70, typical gap $15.14, worst $559.71
- Coinbase would have named the wrong winner: 167/7998 (2.1%)
- Rounds settling within $10 of the target: 1000, wrong winner 156 (16%)
- Rounds settling within $25 of the target: 2431, wrong winner 163 (7%)
- Rounds settling within $50 of the target: 4204, wrong winner 163 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1096 (goal: 300)
- Simulated paper trades: 282 · no-trade (expired/unconfirmed): 814
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/282 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -290.09 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1126
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 553/1096 | 543 | 0 | +636.03 |
| 10s | 483/1096 | 613 | 0 | +446.80 |
| 20s | 384/1096 | 712 | 0 | +16.17 |
| 30s | 282/1096 | 814 | 0 | -290.09 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 803 · loops: 1324712 · loops over 5s: 84 (0.01%)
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
