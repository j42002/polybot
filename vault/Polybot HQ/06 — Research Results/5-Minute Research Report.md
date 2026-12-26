---
polybot_auto: true
updated: 2026-12-26 15:45 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-26 15:44 UTC | 40681 checkpoints logged | 36976 graded | 8269 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8221 settled rounds observed · 1112 alerts (1085 delivered) · **275 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 162/7847 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 811
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 8221 rounds -> model sharper
3. **Simulated profit after fees:** -300.60 on 275 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.50 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 275 trades at the live 0.11 coefficient -323.94 · zero fee -153.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 543/1085 · 10s 474/1085 · 20s 376/1085 · 30s 275/1085
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 788 runs, stalls over 5s 83/1299966 loops, longest BTC price gap 1162.7s · checks with no market quote 3594/40409 (book fallback used 13954) · bad close samples 177 · undelivered alerts 27 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 275/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 275/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 668/1083 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 275 tickets at every delay (right 115/275): 5s -389.15 · 10s -395.53 · 20s -388.58 · 30s -300.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 267, of which right 182/267. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6744 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6697 | 66.1% | 65.3% | +0.008 | -0.003 to +0.019 | $+512.36 | NO EDGE |
| Lean (bet the side BTC is on now) | 6707 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+274.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3309 | 45.1% | 38.6% | +0.065 | +0.050 to +0.081 | $+2165.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1313 | 63.9% | 50.7% | +0.132 | +0.106 to +0.157 | $+1727.53 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (7152 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7090 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1195.67 | PASSES |
| Lean (bet the side BTC is on now) | 7104 | 72.6% | 71.8% | +0.009 | -0.002 to +0.019 | $+608.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4031 | 38.2% | 33.2% | +0.051 | +0.038 to +0.064 | $+2038.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 793 | 63.3% | 50.8% | +0.125 | +0.092 to +0.157 | $+987.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7327 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7234 | 66.2% | 63.5% | +0.026 | +0.017 to +0.036 | $+1902.92 | PASSES |
| Lean (bet the side BTC is on now) | 7250 | 75.8% | 75.0% | +0.008 | -0.002 to +0.017 | $+545.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4510 | 32.1% | 28.3% | +0.038 | +0.026 to +0.049 | $+1697.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 260 | 85.8% | 72.2% | +0.136 | +0.093 to +0.179 | $+353.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (7901 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7417 | 62.1% | 59.5% | +0.026 | +0.018 to +0.034 | $+1923.06 | PASSES |
| Lean (bet the side BTC is on now) | 7314 | 82.0% | 79.8% | +0.022 | +0.014 to +0.031 | $+1629.29 | PASSES |
| Edge (model beats the ask by 3c+) | 5879 | 22.2% | 20.0% | +0.023 | +0.014 to +0.031 | $+1324.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 229 | 90.4% | 72.3% | +0.181 | +0.143 to +0.220 | $+415.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1301 -> **model is sharper**

## 1:00 left (7852 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5935 | 50.2% | 47.2% | +0.030 | +0.022 to +0.038 | $+1777.07 | PASSES |
| Lean (bet the side BTC is on now) | 4962 | 86.9% | 81.8% | +0.051 | +0.042 to +0.060 | $+2516.66 | PASSES |
| Edge (model beats the ask by 3c+) | 6904 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1893.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8235, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8233, bias $-1.47, sd $33.00 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9048 | 4634 | 55% | 57% |
| 60%-70% | 8214 | 5027 | 65% | 71% |
| 70%-80% | 6545 | 4481 | 75% | 83% |
| 80%-90% | 13158 | 6100 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8221 | 36796 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8269 (8221 with decision logging, v16+)
- Markets with a signal: 2379
- Alerts attempted: 1112 · delivered: 1085 · delivery failed: 27
- Simulated fills (quote available, size not verified): 275
- Expired alerts: 810 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 950 markets, would have won 657, +929.70 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 421 markets, would have won 337, +1138.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1030/1085 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8658 · valid comparisons: 7847
- Missing/untrusted: 177 sampling gaps (>6s hole or <20 samples), 596 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.75, typical gap $15.27, worst $559.71
- Coinbase would have named the wrong winner: 162/7847 (2.1%)
- Rounds settling within $10 of the target: 944, wrong winner 151 (16%)
- Rounds settling within $25 of the target: 2334, wrong winner 158 (7%)
- Rounds settling within $50 of the target: 4077, wrong winner 158 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1083 (goal: 300)
- Simulated paper trades: 275 · no-trade (expired/unconfirmed): 808
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/275 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -300.60 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1112
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 542/1083 | 541 | 0 | +634.80 |
| 10s | 473/1083 | 610 | 0 | +460.00 |
| 20s | 376/1083 | 707 | 0 | +15.79 |
| 30s | 275/1083 | 808 | 0 | -300.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 788 · loops: 1299966 · loops over 5s: 83 (0.01%)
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
