---
polybot_auto: true
updated: 2026-12-26 16:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-26 16:41 UTC | 40731 checkpoints logged | 37008 graded | 8279 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8231 settled rounds observed · 1114 alerts (1086 delivered) · **275 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 163/7856 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 813
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 8231 rounds -> model sharper
3. **Simulated profit after fees:** -300.60 on 275 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.50 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 275 trades at the live 0.11 coefficient -323.94 · zero fee -153.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 544/1086 · 10s 475/1086 · 20s 377/1086 · 30s 276/1086
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 789 runs, stalls over 5s 84/1301612 loops, longest BTC price gap 1162.7s · checks with no market quote 3609/40459 (book fallback used 13956) · bad close samples 178 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 275/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 275/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 669/1084 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 275 tickets at every delay (right 115/275): 5s -389.15 · 10s -395.53 · 20s -388.58 · 30s -300.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 268, of which right 183/268. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6747 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6700 | 66.1% | 65.3% | +0.007 | -0.004 to +0.018 | $+496.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 6710 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+258.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3309 | 45.1% | 38.6% | +0.065 | +0.050 to +0.081 | $+2165.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1313 | 63.9% | 50.7% | +0.132 | +0.106 to +0.157 | $+1727.53 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2098 -> **model is sharper**

## 3:30 left (7157 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7095 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1197.71 | PASSES |
| Lean (bet the side BTC is on now) | 7109 | 72.6% | 71.8% | +0.009 | -0.001 to +0.019 | $+610.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4034 | 38.2% | 33.2% | +0.051 | +0.038 to +0.064 | $+2041.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 796 | 63.3% | 50.9% | +0.124 | +0.092 to +0.157 | $+990.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (7333 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7240 | 66.2% | 63.5% | +0.026 | +0.017 to +0.036 | $+1902.50 | PASSES |
| Lean (bet the side BTC is on now) | 7256 | 75.8% | 75.0% | +0.008 | -0.002 to +0.017 | $+544.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4513 | 32.1% | 28.3% | +0.038 | +0.026 to +0.049 | $+1696.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 260 | 85.8% | 72.2% | +0.136 | +0.093 to +0.179 | $+353.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (7910 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7426 | 62.1% | 59.5% | +0.026 | +0.018 to +0.034 | $+1909.89 | PASSES |
| Lean (bet the side BTC is on now) | 7323 | 82.0% | 79.8% | +0.022 | +0.014 to +0.030 | $+1616.12 | PASSES |
| Edge (model beats the ask by 3c+) | 5887 | 22.2% | 20.0% | +0.022 | +0.014 to +0.031 | $+1314.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 229 | 90.4% | 72.3% | +0.181 | +0.143 to +0.220 | $+415.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1302 -> **model is sharper**

## 1:00 left (7861 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5942 | 50.2% | 47.2% | +0.030 | +0.022 to +0.038 | $+1779.34 | PASSES |
| Lean (bet the side BTC is on now) | 4969 | 86.9% | 81.8% | +0.050 | +0.041 to +0.059 | $+2499.95 | PASSES |
| Edge (model beats the ask by 3c+) | 6913 | 14.6% | 11.9% | +0.028 | +0.022 to +0.034 | $+1905.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8245, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8243, bias $-1.47, sd $32.98 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9059 | 4639 | 55% | 57% |
| 60%-70% | 8221 | 5033 | 65% | 71% |
| 70%-80% | 6551 | 4487 | 75% | 83% |
| 80%-90% | 13166 | 6105 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8231 | 36828 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8279 (8231 with decision logging, v16+)
- Markets with a signal: 2382
- Alerts attempted: 1114 · delivered: 1086 · delivery failed: 28
- Simulated fills (quote available, size not verified): 276
- Expired alerts: 810 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 950 markets, would have won 657, +929.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 421 markets, would have won 337, +1138.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 8 markets, would have won 3, -11.88 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1031/1086 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8669 · valid comparisons: 7856
- Missing/untrusted: 178 sampling gaps (>6s hole or <20 samples), 597 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.75, typical gap $15.26, worst $559.71
- Coinbase would have named the wrong winner: 163/7856 (2.1%)
- Rounds settling within $10 of the target: 949, wrong winner 152 (16%)
- Rounds settling within $25 of the target: 2340, wrong winner 159 (7%)
- Rounds settling within $50 of the target: 4084, wrong winner 159 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1084 (goal: 300)
- Simulated paper trades: 275 · no-trade (expired/unconfirmed): 809
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/275 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -300.60 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1114
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 543/1084 | 541 | 0 | +642.24 |
| 10s | 474/1084 | 610 | 0 | +467.44 |
| 20s | 376/1084 | 708 | 0 | +15.79 |
| 30s | 275/1084 | 809 | 0 | -300.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 789 · loops: 1301612 · loops over 5s: 84 (0.01%)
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
