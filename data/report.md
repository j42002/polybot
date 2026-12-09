# polybot report

Updated 2026-12-09 19:25 UTC | 19130 checkpoints logged | 18427 graded | 3898 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3850 settled rounds observed · 578 alerts (570 delivered) · **149 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3678 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 309
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1582 on 3850 rounds -> model sharper
3. **Simulated profit after fees:** -175.24 on 149 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.07 to +0.72
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 149 trades at the live 0.11 coefficient -188.08 · zero fee -94.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 261/570 · 10s 241/570 · 20s 204/570 · 30s 149/570
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 363 runs, stalls over 5s 33/598857 loops, longest BTC price gap 21.8s · checks with no market quote 590/18858 (book fallback used 7253) · bad close samples 76 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 149/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 149/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 346/568 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 149 tickets at every delay (right 62/149): 5s -211.19 · 10s -218.98 · 20s -204.84 · 30s -175.24. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 112, of which right 78/112. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3517 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3480 | 66.4% | 65.5% | +0.009 | -0.007 to +0.024 | $+299.62 | NO EDGE |
| Lean (bet the side BTC is on now) | 3483 | 67.9% | 67.7% | +0.002 | -0.013 to +0.017 | $+76.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1771 | 45.1% | 38.1% | +0.069 | +0.048 to +0.090 | $+1225.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 702 | 63.1% | 50.6% | +0.125 | +0.090 to +0.161 | $+880.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2115 -> **model is sharper**

## 3:30 left (3726 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3678 | 66.5% | 64.4% | +0.021 | +0.007 to +0.034 | $+755.83 | PASSES |
| Lean (bet the side BTC is on now) | 3684 | 73.0% | 71.8% | +0.012 | -0.002 to +0.026 | $+437.28 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2142 | 37.6% | 32.8% | +0.048 | +0.030 to +0.066 | $+1027.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 413 | 62.7% | 51.3% | +0.114 | +0.069 to +0.159 | $+470.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1868 -> **model is sharper**

## 3:00 left (3749 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3682 | 67.0% | 63.9% | +0.031 | +0.018 to +0.044 | $+1137.35 | PASSES |
| Lean (bet the side BTC is on now) | 3686 | 76.0% | 75.4% | +0.006 | -0.007 to +0.019 | $+215.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2380 | 31.7% | 28.1% | +0.036 | +0.020 to +0.052 | $+858.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 148 | 87.8% | 72.4% | +0.155 | +0.101 to +0.208 | $+228.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1668 -> **model is sharper**

## 2:00 left (3745 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3457 | 61.2% | 59.0% | +0.022 | +0.010 to +0.033 | $+744.20 | PASSES |
| Lean (bet the side BTC is on now) | 3389 | 82.3% | 80.3% | +0.020 | +0.008 to +0.032 | $+677.49 | PASSES |
| Edge (model beats the ask by 3c+) | 2816 | 20.7% | 19.1% | +0.015 | +0.003 to +0.027 | $+427.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 94 | 90.4% | 73.1% | +0.174 | +0.113 to +0.234 | $+163.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1266 -> **market is sharper**

## 1:00 left (3690 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2712 | 49.3% | 45.9% | +0.034 | +0.023 to +0.046 | $+931.04 | PASSES |
| Lean (bet the side BTC is on now) | 2218 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1146.30 | PASSES |
| Edge (model beats the ask by 3c+) | 3256 | 14.6% | 11.7% | +0.030 | +0.021 to +0.039 | $+973.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3867, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3866, bias $-4.16, sd $36.47 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4534 | 2287 | 55% | 57% |
| 60%-70% | 4072 | 2463 | 65% | 70% |
| 70%-80% | 3288 | 2203 | 75% | 82% |
| 80%-90% | 6522 | 2910 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3850 | 18247 | 0.1543 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3898 (3850 with decision logging, v16+)
- Markets with a signal: 1231
- Alerts attempted: 578 · delivered: 570 · delivery failed: 8
- Simulated fills (quote available, size not verified): 149
- Expired alerts: 421 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 491 markets, would have won 335, +439.95 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 229 markets, would have won 183, +630.09 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 528/570 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3987 · valid comparisons: 3678
- Missing/untrusted: 76 sampling gaps (>6s hole or <20 samples), 201 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.43, typical gap $8.14, worst $359.05
- Coinbase would have named the wrong winner: 94/3678 (2.6%)
- Rounds settling within $10 of the target: 376, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 945, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1682, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 568 (goal: 300)
- Simulated paper trades: 149 · no-trade (expired/unconfirmed): 419
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/149 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -175.24 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 578
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1592 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 261/568 | 307 | 0 | +257.81 |
| 10s | 241/568 | 327 | 0 | +196.26 |
| 20s | 204/568 | 364 | 0 | +13.50 |
| 30s | 149/568 | 419 | 0 | -175.24 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 363 · loops: 598857 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
