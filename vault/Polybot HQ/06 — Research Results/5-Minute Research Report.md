---
polybot_auto: true
updated: 2026-12-27 19:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-27 19:20 UTC | 42195 checkpoints logged | 37966 graded | 8573 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8525 settled rounds observed · 1135 alerts (1107 delivered) · **284 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 169/8139 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 837
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1578 on 8525 rounds -> model sharper
3. **Simulated profit after fees:** -311.49 on 284 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 284 trades at the live 0.11 coefficient -335.65 · zero fee -158.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 562/1107 · 10s 492/1107 · 20s 388/1107 · 30s 284/1107
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 817 runs, stalls over 5s 84/1347811 loops, longest BTC price gap 1162.7s · checks with no market quote 4118/41923 (book fallback used 14090) · bad close samples 182 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 284/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 284/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 680/1106 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 284 tickets at every delay (right 118/284): 5s -409.99 · 10s -416.59 · 20s -399.26 · 30s -311.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 278, of which right 190/278. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6859 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6812 | 66.0% | 65.3% | +0.006 | -0.005 to +0.017 | $+418.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 6822 | 67.8% | 67.5% | +0.002 | -0.008 to +0.013 | $+162.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3362 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2220.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1333 | 64.1% | 50.8% | +0.133 | +0.108 to +0.158 | $+1773.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2104 -> **model is sharper**

## 3:30 left (7301 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7238 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1210.03 | PASSES |
| Lean (bet the side BTC is on now) | 7253 | 72.4% | 71.7% | +0.008 | -0.002 to +0.017 | $+544.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4113 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+2003.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 828 | 62.6% | 50.8% | +0.117 | +0.085 to +0.149 | $+971.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1847 vs market 0.1891 -> **model is sharper**

## 3:00 left (7493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7400 | 66.0% | 63.4% | +0.026 | +0.016 to +0.035 | $+1906.71 | PASSES |
| Lean (bet the side BTC is on now) | 7416 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+526.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4609 | 32.2% | 28.5% | +0.037 | +0.026 to +0.048 | $+1706.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 268 | 85.4% | 72.1% | +0.134 | +0.091 to +0.176 | $+358.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1668 vs market 0.1689 -> **model is sharper**

## 2:00 left (8168 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7677 | 61.9% | 59.4% | +0.024 | +0.016 to +0.032 | $+1859.80 | PASSES |
| Lean (bet the side BTC is on now) | 7573 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1521.48 | PASSES |
| Edge (model beats the ask by 3c+) | 6067 | 22.4% | 20.1% | +0.023 | +0.014 to +0.031 | $+1369.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 238 | 89.9% | 72.3% | +0.176 | +0.138 to +0.215 | $+419.76 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1310 vs market 0.1312 -> **model is sharper**

## 1:00 left (8145 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6173 | 50.5% | 47.4% | +0.031 | +0.024 to +0.039 | $+1939.97 | PASSES |
| Lean (bet the side BTC is on now) | 5181 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2635.31 | PASSES |
| Edge (model beats the ask by 3c+) | 7169 | 14.7% | 12.0% | +0.027 | +0.021 to +0.033 | $+1940.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0837 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8539, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8537, bias $-1.35, sd $32.49 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9319 | 4778 | 55% | 57% |
| 60%-70% | 8444 | 5174 | 65% | 71% |
| 70%-80% | 6729 | 4628 | 75% | 83% |
| 80%-90% | 13463 | 6283 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8525 | 37786 | 0.1542 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8573 (8525 with decision logging, v16+)
- Markets with a signal: 2441
- Alerts attempted: 1135 · delivered: 1107 · delivery failed: 28
- Simulated fills (quote available, size not verified): 284
- Expired alerts: 823 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 977 markets, would have won 673, +930.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 432 markets, would have won 346, +1166.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 55 markets, would have won 45, +98.21 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1052/1107 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8976 · valid comparisons: 8139
- Missing/untrusted: 182 sampling gaps (>6s hole or <20 samples), 617 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.65, typical gap $15.02, worst $559.71
- Coinbase would have named the wrong winner: 169/8139 (2.1%)
- Rounds settling within $10 of the target: 1027, wrong winner 158 (15%)
- Rounds settling within $25 of the target: 2492, wrong winner 165 (7%)
- Rounds settling within $50 of the target: 4302, wrong winner 165 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1106 (goal: 300)
- Simulated paper trades: 284 · no-trade (expired/unconfirmed): 822
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/284 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -311.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1135
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 562/1106 | 544 | 0 | +676.97 |
| 10s | 492/1106 | 614 | 0 | +487.52 |
| 20s | 388/1106 | 718 | 0 | +20.71 |
| 30s | 284/1106 | 822 | 0 | -311.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 817 · loops: 1347811 · loops over 5s: 84 (0.01%)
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
