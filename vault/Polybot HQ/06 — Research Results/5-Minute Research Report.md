---
polybot_auto: true
updated: 2027-01-01 07:37 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-01 06:42 UTC | 47938 checkpoints logged | 42141 graded | 9733 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9685 settled rounds observed · 1262 alerts (1225 delivered) · **324 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 195/9251 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 956
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1570 on 9685 rounds -> model sharper
3. **Simulated profit after fees:** -364.87 on 324 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.16
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 324 trades at the live 0.11 coefficient -392.40 · zero fee -190.72. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 642/1225 · 10s 563/1225 · 20s 430/1225 · 30s 324/1225
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 929 runs, stalls over 5s 99/1532560 loops, longest BTC price gap 1162.7s · checks with no market quote 5687/47666 (book fallback used 15093) · bad close samples 201 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 324/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 324/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 744/1224 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 324 tickets at every delay (right 135/324): 5s -455.45 · 10s -465.29 · 20s -452.06 · 30s -364.87. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 318, of which right 213/318. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7454 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7406 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+456.60 | NO EDGE |
| Lean (bet the side BTC is on now) | 7417 | 67.9% | 67.5% | +0.004 | -0.007 to +0.014 | $+260.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3649 | 45.1% | 38.7% | +0.065 | +0.050 to +0.079 | $+2361.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1462 | 63.7% | 50.7% | +0.130 | +0.106 to +0.154 | $+1903.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (7976 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7911 | 65.7% | 64.1% | +0.016 | +0.006 to +0.025 | $+1246.98 | PASSES |
| Lean (bet the side BTC is on now) | 7927 | 72.4% | 71.6% | +0.008 | -0.001 to +0.018 | $+648.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4479 | 38.3% | 33.5% | +0.049 | +0.036 to +0.061 | $+2178.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 911 | 62.5% | 50.9% | +0.115 | +0.085 to +0.146 | $+1050.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (8227 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8126 | 65.9% | 63.5% | +0.024 | +0.016 to +0.033 | $+1985.10 | PASSES |
| Lean (bet the side BTC is on now) | 8141 | 75.7% | 74.8% | +0.008 | -0.001 to +0.017 | $+665.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5072 | 32.4% | 28.6% | +0.039 | +0.028 to +0.049 | $+1953.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 292 | 85.6% | 72.2% | +0.134 | +0.094 to +0.175 | $+392.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1687 -> **model is sharper**

## 2:00 left (9226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8654 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2145.36 | PASSES |
| Lean (bet the side BTC is on now) | 8530 | 81.6% | 79.6% | +0.020 | +0.012 to +0.028 | $+1711.51 | PASSES |
| Edge (model beats the ask by 3c+) | 6890 | 22.5% | 20.2% | +0.024 | +0.016 to +0.032 | $+1632.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 90.2% | 72.2% | +0.180 | +0.144 to +0.215 | $+493.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (9258 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7010 | 50.4% | 47.3% | +0.032 | +0.024 to +0.039 | $+2213.83 | PASSES |
| Lean (bet the side BTC is on now) | 5882 | 86.5% | 81.3% | +0.051 | +0.043 to +0.060 | $+3020.43 | PASSES |
| Edge (model beats the ask by 3c+) | 8157 | 14.8% | 12.0% | +0.028 | +0.022 to +0.033 | $+2251.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9699, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9697, bias $-1.44, sd $31.05 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10258 | 5295 | 55% | 57% |
| 60%-70% | 9280 | 5705 | 65% | 71% |
| 70%-80% | 7479 | 5166 | 75% | 83% |
| 80%-90% | 15113 | 7107 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9685 | 41961 | 0.1534 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9733 (9685 with decision logging, v16+)
- Markets with a signal: 2695
- Alerts attempted: 1262 · delivered: 1225 · delivery failed: 37
- Simulated fills (quote available, size not verified): 324
- Expired alerts: 901 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1083 markets, would have won 753, +1072.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 464 markets, would have won 372, +1254.95 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1167/1225 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10207 · valid comparisons: 9251
- Missing/untrusted: 201 sampling gaps (>6s hole or <20 samples), 717 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.70, typical gap $14.18, worst $559.71
- Coinbase would have named the wrong winner: 195/9251 (2.1%)
- Rounds settling within $10 of the target: 1217, wrong winner 180 (15%)
- Rounds settling within $25 of the target: 2896, wrong winner 191 (7%)
- Rounds settling within $50 of the target: 4980, wrong winner 191 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1224 (goal: 300)
- Simulated paper trades: 324 · no-trade (expired/unconfirmed): 900
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 135/324 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -364.87 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1262
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 642/1224 | 582 | 0 | +663.59 |
| 10s | 563/1224 | 661 | 0 | +472.93 |
| 20s | 430/1224 | 794 | 0 | -14.90 |
| 30s | 324/1224 | 900 | 0 | -364.87 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 929 · loops: 1532560 · loops over 5s: 99 (0.01%)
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
