# polybot report

Updated 2026-12-05 22:27 UTC | 14014 checkpoints logged | 13499 graded | 2857 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2809 settled rounds observed · 437 alerts (430 delivered) · **120 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2712 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 198
2. **Model vs market accuracy (Brier, lower is better):** model 0.1559 vs market 0.1589 on 2809 rounds -> model sharper
3. **Simulated profit after fees:** -188.85 on 120 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.62 to +0.47
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 120 trades at the live 0.11 coefficient -199.10 · zero fee -124.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 204/430 · 10s 192/430 · 20s 165/430 · 30s 120/430
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 265 runs, stalls over 5s 21/437180 loops, longest BTC price gap 21.8s · checks with no market quote 418/13742 (book fallback used 5496) · bad close samples 56 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 120/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 120/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 256/430 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 120 tickets at every delay (right 49/120): 5s -200.47 · 10s -205.67 · 20s -195.29 · 30s -188.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 84, of which right 57/84. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2575 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2563 | 66.8% | 65.3% | +0.015 | -0.002 to +0.033 | $+390.62 | NO EDGE |
| Lean (bet the side BTC is on now) | 2566 | 67.9% | 67.5% | +0.004 | -0.014 to +0.021 | $+91.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1332 | 45.8% | 39.1% | +0.067 | +0.043 to +0.091 | $+890.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 561 | 62.6% | 50.8% | +0.118 | +0.078 to +0.157 | $+660.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2107 -> **model is sharper**

## 3:30 left (2726 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2705 | 65.5% | 64.2% | +0.013 | -0.004 to +0.029 | $+341.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 2711 | 72.3% | 71.6% | +0.007 | -0.009 to +0.024 | $+202.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1590 | 37.6% | 33.4% | +0.042 | +0.021 to +0.063 | $+669.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 308 | 60.4% | 51.0% | +0.094 | +0.040 to +0.147 | $+288.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1855 vs market 0.1886 -> **model is sharper**

## 3:00 left (2748 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2715 | 67.3% | 63.9% | +0.034 | +0.019 to +0.049 | $+921.85 | PASSES |
| Lean (bet the side BTC is on now) | 2718 | 75.8% | 75.2% | +0.006 | -0.009 to +0.021 | $+164.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1760 | 32.3% | 28.8% | +0.035 | +0.017 to +0.054 | $+623.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 121 | 86.8% | 72.0% | +0.147 | +0.086 to +0.209 | $+178.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1678 -> **model is sharper**

## 2:00 left (2744 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2548 | 61.1% | 59.6% | +0.016 | +0.002 to +0.030 | $+396.35 | PASSES |
| Lean (bet the side BTC is on now) | 2501 | 81.7% | 80.2% | +0.015 | +0.001 to +0.029 | $+380.57 | PASSES |
| Edge (model beats the ask by 3c+) | 2079 | 20.9% | 19.7% | +0.012 | -0.002 to +0.026 | $+258.50 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1281 -> **market is sharper**

## 1:00 left (2706 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1988 | 49.3% | 46.3% | +0.031 | +0.017 to +0.044 | $+611.25 | PASSES |
| Lean (bet the side BTC is on now) | 1639 | 86.1% | 81.5% | +0.046 | +0.029 to +0.062 | $+748.30 | PASSES |
| Edge (model beats the ask by 3c+) | 2406 | 14.5% | 11.8% | +0.027 | +0.017 to +0.038 | $+661.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2852, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2851, bias $-5.03, sd $39.29 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3284 | 1668 | 55% | 57% |
| 60%-70% | 2985 | 1799 | 65% | 71% |
| 70%-80% | 2435 | 1618 | 75% | 81% |
| 80%-90% | 4784 | 2127 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2809 | 13319 | 0.1559 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2857 (2809 with decision logging, v16+)
- Markets with a signal: 963
- Alerts attempted: 437 · delivered: 430 · delivery failed: 7
- Simulated fills (quote available, size not verified): 120
- Expired alerts: 310 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 382 markets, would have won 256, +285.14 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 195 markets, would have won 152, +502.79 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 392/430 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2910 · valid comparisons: 2712
- Missing/untrusted: 56 sampling gaps (>6s hole or <20 samples), 134 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.56, typical gap $8.94, worst $359.05
- Coinbase would have named the wrong winner: 82/2712 (3.0%)
- Rounds settling within $10 of the target: 301, wrong winner 76 (25%)
- Rounds settling within $25 of the target: 746, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1305, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 430 (goal: 300)
- Simulated paper trades: 120 · no-trade (expired/unconfirmed): 310
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/120 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -188.85 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 437
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 204/430 | 226 | 0 | +107.45 |
| 10s | 192/430 | 238 | 0 | +75.71 |
| 20s | 165/430 | 265 | 0 | -25.13 |
| 30s | 120/430 | 310 | 0 | -188.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 265 · loops: 437180 · loops over 5s: 21 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
