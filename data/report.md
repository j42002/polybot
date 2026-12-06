# polybot report

Updated 2026-12-06 10:47 UTC | 14691 checkpoints logged | 14128 graded | 2989 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2941 settled rounds observed · 454 alerts (447 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2839 valid rounds (2.9%) where Coinbase points at the wrong winner · missing 213
2. **Model vs market accuracy (Brier, lower is better):** model 0.1553 vs market 0.1584 on 2941 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 208/447 · 10s 196/447 · 20s 167/447 · 30s 122/447
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 278 runs, stalls over 5s 23/458627 loops, longest BTC price gap 21.8s · checks with no market quote 449/14419 (book fallback used 5726) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 266/446 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2698 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2686 | 66.9% | 65.4% | +0.015 | -0.002 to +0.033 | $+413.65 | NO EDGE |
| Lean (bet the side BTC is on now) | 2689 | 68.0% | 67.5% | +0.005 | -0.013 to +0.022 | $+121.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1388 | 45.8% | 39.0% | +0.068 | +0.045 to +0.092 | $+945.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 583 | 62.6% | 50.7% | +0.119 | +0.080 to +0.158 | $+692.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2107 -> **model is sharper**

## 3:30 left (2853 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2832 | 65.8% | 64.2% | +0.016 | -0.000 to +0.032 | $+449.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 2838 | 72.7% | 71.6% | +0.010 | -0.006 to +0.026 | $+291.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1655 | 37.9% | 33.4% | +0.045 | +0.025 to +0.066 | $+747.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 322 | 61.5% | 51.2% | +0.103 | +0.052 to +0.155 | $+332.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (2876 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2842 | 67.3% | 63.9% | +0.034 | +0.019 to +0.049 | $+971.08 | PASSES |
| Lean (bet the side BTC is on now) | 2846 | 75.9% | 75.2% | +0.007 | -0.008 to +0.022 | $+211.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1836 | 32.2% | 28.7% | +0.035 | +0.017 to +0.053 | $+646.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1669 -> **model is sharper**

## 2:00 left (2871 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2667 | 60.8% | 59.4% | +0.014 | +0.000 to +0.028 | $+376.31 | PASSES |
| Lean (bet the side BTC is on now) | 2617 | 81.9% | 80.2% | +0.017 | +0.003 to +0.031 | $+444.14 | PASSES |
| Edge (model beats the ask by 3c+) | 2174 | 20.7% | 19.6% | +0.010 | -0.003 to +0.024 | $+223.23 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 78 | 88.5% | 72.6% | +0.159 | +0.087 to +0.231 | $+124.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1272 -> **market is sharper**

## 1:00 left (2830 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2082 | 49.5% | 46.3% | +0.033 | +0.019 to +0.046 | $+677.35 | PASSES |
| Lean (bet the side BTC is on now) | 1714 | 86.3% | 81.6% | +0.047 | +0.031 to +0.063 | $+806.97 | PASSES |
| Edge (model beats the ask by 3c+) | 2511 | 14.4% | 11.7% | +0.027 | +0.017 to +0.037 | $+674.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0832 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2984, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2983, bias $-4.90, sd $38.90 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3438 | 1749 | 55% | 57% |
| 60%-70% | 3106 | 1879 | 65% | 71% |
| 70%-80% | 2555 | 1695 | 75% | 82% |
| 80%-90% | 5018 | 2229 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2941 | 13948 | 0.1553 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2989 (2941 with decision logging, v16+)
- Markets with a signal: 1001
- Alerts attempted: 454 · delivered: 447 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 325 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 395 markets, would have won 265, +308.14 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 203 markets, would have won 160, +540.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 408/447 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3052 · valid comparisons: 2839
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 147 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.38, typical gap $8.79, worst $359.05
- Coinbase would have named the wrong winner: 83/2839 (2.9%)
- Rounds settling within $10 of the target: 310, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 769, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1348, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 446 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 324
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 454
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 208/446 | 238 | 0 | +157.10 |
| 10s | 196/446 | 250 | 0 | +125.36 |
| 20s | 167/446 | 279 | 0 | +0.52 |
| 30s | 122/446 | 324 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 278 · loops: 458627 · loops over 5s: 23 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
