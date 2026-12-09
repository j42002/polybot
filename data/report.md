# polybot report

Updated 2026-12-09 22:15 UTC | 19287 checkpoints logged | 18577 graded | 3930 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3882 settled rounds observed · 583 alerts (575 delivered) · **151 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3708 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 312
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 3882 rounds -> model sharper
3. **Simulated profit after fees:** -174.72 on 151 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.04 to +0.72
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 151 trades at the live 0.11 coefficient -187.75 · zero fee -92.33. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 264/575 · 10s 244/575 · 20s 207/575 · 30s 151/575
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 366 runs, stalls over 5s 33/603807 loops, longest BTC price gap 21.8s · checks with no market quote 596/19015 (book fallback used 7309) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 151/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 151/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 349/573 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 151 tickets at every delay (right 63/151): 5s -215.25 · 10s -223.04 · 20s -208.90 · 30s -174.72. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 113, of which right 79/113. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3546 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3509 | 66.3% | 65.5% | +0.008 | -0.008 to +0.023 | $+269.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 3512 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+64.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1788 | 44.9% | 38.1% | +0.068 | +0.048 to +0.089 | $+1219.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 707 | 63.1% | 50.5% | +0.125 | +0.090 to +0.160 | $+886.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2116 -> **model is sharper**

## 3:30 left (3756 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3708 | 66.4% | 64.4% | +0.020 | +0.006 to +0.034 | $+738.89 | PASSES |
| Lean (bet the side BTC is on now) | 3714 | 72.9% | 71.8% | +0.011 | -0.002 to +0.025 | $+424.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2159 | 37.7% | 32.8% | +0.049 | +0.031 to +0.067 | $+1055.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 415 | 62.7% | 51.3% | +0.114 | +0.069 to +0.159 | $+471.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1870 -> **model is sharper**

## 3:00 left (3779 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3712 | 67.0% | 63.8% | +0.032 | +0.019 to +0.045 | $+1175.77 | PASSES |
| Lean (bet the side BTC is on now) | 3716 | 76.0% | 75.4% | +0.006 | -0.007 to +0.019 | $+230.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2401 | 31.7% | 28.1% | +0.036 | +0.020 to +0.051 | $+861.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 149 | 87.9% | 72.4% | +0.155 | +0.101 to +0.208 | $+230.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1669 -> **model is sharper**

## 2:00 left (3776 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3487 | 61.3% | 59.1% | +0.023 | +0.011 to +0.034 | $+785.06 | PASSES |
| Lean (bet the side BTC is on now) | 3419 | 82.2% | 80.2% | +0.020 | +0.008 to +0.032 | $+684.39 | PASSES |
| Edge (model beats the ask by 3c+) | 2838 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+431.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 94 | 90.4% | 73.1% | +0.174 | +0.113 to +0.234 | $+163.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1265 -> **market is sharper**

## 1:00 left (3720 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2735 | 49.3% | 45.8% | +0.034 | +0.023 to +0.046 | $+940.37 | PASSES |
| Lean (bet the side BTC is on now) | 2238 | 86.6% | 81.3% | +0.052 | +0.038 to +0.066 | $+1169.02 | PASSES |
| Edge (model beats the ask by 3c+) | 3282 | 14.6% | 11.7% | +0.030 | +0.021 to +0.038 | $+976.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3899, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3898, bias $-4.13, sd $36.47 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4582 | 2309 | 55% | 57% |
| 60%-70% | 4102 | 2485 | 65% | 70% |
| 70%-80% | 3319 | 2220 | 75% | 83% |
| 80%-90% | 6563 | 2930 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3882 | 18397 | 0.1544 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3930 (3882 with decision logging, v16+)
- Markets with a signal: 1239
- Alerts attempted: 583 · delivered: 575 · delivery failed: 8
- Simulated fills (quote available, size not verified): 151
- Expired alerts: 424 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 493 markets, would have won 337, +446.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 230 markets, would have won 183, +625.45 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 533/575 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4020 · valid comparisons: 3708
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 203 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.38, typical gap $8.13, worst $359.05
- Coinbase would have named the wrong winner: 94/3708 (2.5%)
- Rounds settling within $10 of the target: 379, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 950, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1691, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 573 (goal: 300)
- Simulated paper trades: 151 · no-trade (expired/unconfirmed): 422
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 63/151 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -174.72 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 583
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1594 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 264/573 | 309 | 0 | +267.01 |
| 10s | 244/573 | 329 | 0 | +205.46 |
| 20s | 207/573 | 366 | 0 | +22.70 |
| 30s | 151/573 | 422 | 0 | -174.72 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 366 · loops: 603807 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
