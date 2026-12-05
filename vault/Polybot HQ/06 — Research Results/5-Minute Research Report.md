---
polybot_auto: true
updated: 2026-12-05 23:24 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 23:24 UTC | 14067 checkpoints logged | 13552 graded | 2868 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2820 settled rounds observed · 440 alerts (433 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2723 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 198
2. **Model vs market accuracy (Brier, lower is better):** model 0.1560 vs market 0.1591 on 2820 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 204/433 · 10s 192/433 · 20s 165/433 · 30s 120/433
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 266 runs, stalls over 5s 21/438830 loops, longest BTC price gap 21.8s · checks with no market quote 420/13795 (book fallback used 5523) · bad close samples 56 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 257/433 delivered alerts (59%) vs average break-even 50% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 84, of which right 57/84. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2584 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2572 | 66.8% | 65.3% | +0.015 | -0.003 to +0.033 | $+381.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 2575 | 67.8% | 67.5% | +0.003 | -0.014 to +0.021 | $+82.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1338 | 45.8% | 39.1% | +0.067 | +0.043 to +0.091 | $+895.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 565 | 62.3% | 50.8% | +0.115 | +0.076 to +0.155 | $+650.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2109 -> **model is sharper**

## 3:30 left (2737 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2716 | 65.6% | 64.2% | +0.013 | -0.003 to +0.030 | $+364.84 | NO EDGE |
| Lean (bet the side BTC is on now) | 2722 | 72.3% | 71.6% | +0.007 | -0.009 to +0.024 | $+198.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1595 | 37.7% | 33.4% | +0.043 | +0.022 to +0.064 | $+681.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 308 | 60.4% | 51.0% | +0.094 | +0.040 to +0.147 | $+288.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1854 vs market 0.1886 -> **model is sharper**

## 3:00 left (2759 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2726 | 67.2% | 63.9% | +0.033 | +0.018 to +0.048 | $+903.95 | PASSES |
| Lean (bet the side BTC is on now) | 2729 | 75.8% | 75.2% | +0.006 | -0.009 to +0.021 | $+162.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1767 | 32.3% | 28.8% | +0.035 | +0.016 to +0.053 | $+611.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 86.8% | 72.0% | +0.147 | +0.086 to +0.209 | $+178.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1678 -> **model is sharper**

## 2:00 left (2755 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2559 | 61.1% | 59.6% | +0.016 | +0.002 to +0.030 | $+399.19 | PASSES |
| Lean (bet the side BTC is on now) | 2512 | 81.7% | 80.2% | +0.015 | +0.000 to +0.029 | $+368.64 | PASSES |
| Edge (model beats the ask by 3c+) | 2085 | 20.9% | 19.7% | +0.012 | -0.002 to +0.026 | $+248.18 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1282 -> **market is sharper**

## 1:00 left (2717 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1994 | 49.4% | 46.2% | +0.032 | +0.018 to +0.046 | $+637.94 | PASSES |
| Lean (bet the side BTC is on now) | 1645 | 86.1% | 81.5% | +0.046 | +0.030 to +0.062 | $+757.21 | PASSES |
| Edge (model beats the ask by 3c+) | 2416 | 14.6% | 11.7% | +0.028 | +0.018 to +0.039 | $+685.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2863, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2862, bias $-5.02, sd $39.30 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3295 | 1675 | 55% | 57% |
| 60%-70% | 2990 | 1804 | 65% | 71% |
| 70%-80% | 2453 | 1627 | 75% | 81% |
| 80%-90% | 4803 | 2135 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2820 | 13372 | 0.156 | 0.1591 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2868 (2820 with decision logging, v16+)
- Markets with a signal: 967
- Alerts attempted: 440 · delivered: 433 · delivery failed: 7
- Simulated fills (quote available, size not verified): 120
- Expired alerts: 313 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 383 markets, would have won 256, +280.71 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 195 markets, would have won 152, +502.79 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 395/433 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2921 · valid comparisons: 2723
- Missing/untrusted: 56 sampling gaps (>6s hole or <20 samples), 134 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.55, typical gap $8.92, worst $359.05
- Coinbase would have named the wrong winner: 83/2723 (3.0%)
- Rounds settling within $10 of the target: 302, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 749, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1308, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 433 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 313
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 440
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 204/433 | 229 | 0 | +107.45 |
| 10s | 192/433 | 241 | 0 | +75.71 |
| 20s | 165/433 | 268 | 0 | -25.13 |
| 30s | 120/433 | 313 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 266 · loops: 438830 · loops over 5s: 21 (0.00%)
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
