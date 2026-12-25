---
polybot_auto: true
updated: 2026-12-25 14:26 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 14:01 UTC | 39272 checkpoints logged | 35872 graded | 7982 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7934 settled rounds observed · 1086 alerts (1062 delivered) · **271 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7574 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 788
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7934 rounds -> model sharper
3. **Simulated profit after fees:** -296.82 on 271 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.51 to +0.32
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 271 trades at the live 0.11 coefficient -319.88 · zero fee -150.93. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 529/1062 · 10s 462/1062 · 20s 369/1062 · 30s 271/1062
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 761 runs, stalls over 5s 78/1255430 loops, longest BTC price gap 1162.7s · checks with no market quote 3286/39000 (book fallback used 13586) · bad close samples 172 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 271/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 271/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 655/1061 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 271 tickets at every delay (right 113/271): 5s -387.19 · 10s -393.57 · 20s -384.77 · 30s -296.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 258, of which right 177/258. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6562 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6516 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+443.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 6525 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+241.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3229 | 45.4% | 38.6% | +0.067 | +0.052 to +0.083 | $+2172.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1287 | 64.1% | 50.7% | +0.134 | +0.108 to +0.159 | $+1720.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2098 -> **model is sharper**

## 3:30 left (6958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6897 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1176.85 | PASSES |
| Lean (bet the side BTC is on now) | 6910 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+546.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3940 | 38.2% | 33.1% | +0.050 | +0.037 to +0.064 | $+1988.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 769 | 62.9% | 50.8% | +0.121 | +0.088 to +0.154 | $+930.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7120 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7027 | 66.2% | 63.5% | +0.027 | +0.017 to +0.036 | $+1890.21 | PASSES |
| Lean (bet the side BTC is on now) | 7043 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+476.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4403 | 32.3% | 28.3% | +0.040 | +0.028 to +0.052 | $+1758.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (7655 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7180 | 62.0% | 59.4% | +0.026 | +0.018 to +0.034 | $+1856.86 | PASSES |
| Lean (bet the side BTC is on now) | 7080 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1646.08 | PASSES |
| Edge (model beats the ask by 3c+) | 5708 | 22.1% | 19.9% | +0.021 | +0.013 to +0.030 | $+1219.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 215 | 90.7% | 72.4% | +0.183 | +0.144 to +0.223 | $+393.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1294 -> **model is sharper**

## 1:00 left (7577 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5708 | 49.9% | 46.9% | +0.030 | +0.022 to +0.038 | $+1734.81 | PASSES |
| Lean (bet the side BTC is on now) | 4771 | 86.8% | 81.8% | +0.050 | +0.040 to +0.059 | $+2378.20 | PASSES |
| Edge (model beats the ask by 3c+) | 6664 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1929.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7948, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7946, bias $-1.48, sd $33.47 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8765 | 4487 | 55% | 57% |
| 60%-70% | 7963 | 4875 | 65% | 71% |
| 70%-80% | 6346 | 4338 | 75% | 83% |
| 80%-90% | 12787 | 5907 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7934 | 35692 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7982 (7934 with decision logging, v16+)
- Markets with a signal: 2315
- Alerts attempted: 1086 · delivered: 1062 · delivery failed: 24
- Simulated fills (quote available, size not verified): 271
- Expired alerts: 791 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 927 markets, would have won 639, +886.61 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 404 markets, would have won 323, +1096.65 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 50 markets, would have won 40, +82.17 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1007/1062 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8362 · valid comparisons: 7574
- Missing/untrusted: 172 sampling gaps (>6s hole or <20 samples), 578 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $15.54, worst $559.71
- Coinbase would have named the wrong winner: 156/7574 (2.1%)
- Rounds settling within $10 of the target: 892, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2225, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3896, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1061 (goal: 300)
- Simulated paper trades: 271 · no-trade (expired/unconfirmed): 790
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 113/271 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -296.82 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1086
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 529/1061 | 532 | 0 | +626.90 |
| 10s | 462/1061 | 599 | 0 | +463.67 |
| 20s | 369/1061 | 692 | 0 | +22.67 |
| 30s | 271/1061 | 790 | 0 | -296.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 761 · loops: 1255430 · loops over 5s: 78 (0.01%)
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
