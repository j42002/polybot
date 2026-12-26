---
polybot_auto: true
updated: 2026-12-26 07:11 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-26 07:10 UTC | 40214 checkpoints logged | 36696 graded | 8175 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8127 settled rounds observed · 1110 alerts (1083 delivered) · **274 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 160/7757 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 803
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 8127 rounds -> model sharper
3. **Simulated profit after fees:** -290.08 on 274 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.35
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 274 trades at the live 0.11 coefficient -313.33 · zero fee -143.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 541/1083 · 10s 472/1083 · 20s 375/1083 · 30s 274/1083
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 779 runs, stalls over 5s 83/1285116 loops, longest BTC price gap 1162.7s · checks with no market quote 3408/39942 (book fallback used 13903) · bad close samples 176 · undelivered alerts 27 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 274/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 274/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 668/1082 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 274 tickets at every delay (right 115/274): 5s -378.63 · 10s -385.01 · 20s -378.06 · 30s -290.08. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 267, of which right 182/267. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6715 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6668 | 66.1% | 65.3% | +0.007 | -0.004 to +0.018 | $+494.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 6678 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+279.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3299 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2174.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1311 | 64.0% | 50.8% | +0.132 | +0.107 to +0.158 | $+1735.27 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2099 -> **model is sharper**

## 3:30 left (7114 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7052 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1198.58 | PASSES |
| Lean (bet the side BTC is on now) | 7066 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+591.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4020 | 38.3% | 33.2% | +0.051 | +0.038 to +0.064 | $+2046.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 792 | 63.3% | 50.9% | +0.124 | +0.091 to +0.157 | $+982.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1886 -> **model is sharper**

## 3:00 left (7282 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7189 | 66.3% | 63.6% | +0.027 | +0.018 to +0.036 | $+1936.97 | PASSES |
| Lean (bet the side BTC is on now) | 7205 | 75.8% | 75.0% | +0.007 | -0.002 to +0.017 | $+538.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4490 | 32.1% | 28.3% | +0.038 | +0.027 to +0.050 | $+1725.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 260 | 85.8% | 72.2% | +0.136 | +0.093 to +0.179 | $+353.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (7824 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7342 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1879.57 | PASSES |
| Lean (bet the side BTC is on now) | 7239 | 82.0% | 79.8% | +0.022 | +0.014 to +0.030 | $+1598.59 | PASSES |
| Edge (model beats the ask by 3c+) | 5829 | 22.2% | 20.0% | +0.022 | +0.013 to +0.030 | $+1275.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 226 | 90.3% | 72.2% | +0.181 | +0.142 to +0.220 | $+409.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1292 vs market 0.1297 -> **model is sharper**

## 1:00 left (7761 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5859 | 50.1% | 47.1% | +0.030 | +0.023 to +0.038 | $+1780.55 | PASSES |
| Lean (bet the side BTC is on now) | 4900 | 86.9% | 81.8% | +0.051 | +0.042 to +0.060 | $+2490.99 | PASSES |
| Edge (model beats the ask by 3c+) | 6822 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+1905.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8141, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8139, bias $-1.49, sd $33.17 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8985 | 4597 | 55% | 57% |
| 60%-70% | 8156 | 4990 | 65% | 71% |
| 70%-80% | 6492 | 4441 | 75% | 83% |
| 80%-90% | 13052 | 6037 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8127 | 36516 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8175 (8127 with decision logging, v16+)
- Markets with a signal: 2373
- Alerts attempted: 1110 · delivered: 1083 · delivery failed: 27
- Simulated fills (quote available, size not verified): 274
- Expired alerts: 809 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 945 markets, would have won 653, +922.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 421 markets, would have won 337, +1138.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1028/1083 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8560 · valid comparisons: 7757
- Missing/untrusted: 176 sampling gaps (>6s hole or <20 samples), 589 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $15.36, worst $559.71
- Coinbase would have named the wrong winner: 160/7757 (2.1%)
- Rounds settling within $10 of the target: 925, wrong winner 149 (16%)
- Rounds settling within $25 of the target: 2296, wrong winner 156 (7%)
- Rounds settling within $50 of the target: 4007, wrong winner 156 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1082 (goal: 300)
- Simulated paper trades: 274 · no-trade (expired/unconfirmed): 808
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/274 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -290.08 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1110
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 541/1082 | 541 | 0 | +645.32 |
| 10s | 472/1082 | 610 | 0 | +470.52 |
| 20s | 375/1082 | 707 | 0 | +26.31 |
| 30s | 274/1082 | 808 | 0 | -290.08 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 779 · loops: 1285116 · loops over 5s: 83 (0.01%)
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
