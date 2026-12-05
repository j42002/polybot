# polybot report

Updated 2026-12-05 14:52 UTC | 13598 checkpoints logged | 13096 graded | 2772 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2724 settled rounds observed · 420 alerts (414 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2632 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 190
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1586 on 2724 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/414 · 10s 190/414 · 20s 163/414 · 30s 119/414
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 257 runs, stalls over 5s 20/423985 loops, longest BTC price gap 21.8s · checks with no market quote 405/13326 (book fallback used 5338) · bad close samples 54 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 247/414 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2497 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2485 | 66.9% | 65.4% | +0.015 | -0.003 to +0.033 | $+379.04 | NO EDGE |
| Lean (bet the side BTC is on now) | 2488 | 67.9% | 67.7% | +0.002 | -0.016 to +0.020 | $+57.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1291 | 45.6% | 39.1% | +0.065 | +0.041 to +0.090 | $+845.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 538 | 62.3% | 50.8% | +0.114 | +0.074 to +0.155 | $+614.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2107 -> **model is sharper**

## 3:30 left (2645 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2624 | 65.5% | 64.2% | +0.013 | -0.003 to +0.030 | $+347.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 2630 | 72.5% | 71.7% | +0.009 | -0.008 to +0.026 | $+235.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1543 | 37.6% | 33.4% | +0.042 | +0.021 to +0.063 | $+646.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 300 | 60.3% | 50.9% | +0.094 | +0.040 to +0.148 | $+282.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1850 vs market 0.1884 -> **model is sharper**

## 3:00 left (2666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2633 | 67.5% | 64.0% | +0.035 | +0.020 to +0.051 | $+927.87 | PASSES |
| Lean (bet the side BTC is on now) | 2636 | 75.9% | 75.2% | +0.007 | -0.009 to +0.022 | $+174.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1711 | 32.0% | 28.8% | +0.032 | +0.013 to +0.050 | $+545.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 120 | 86.7% | 71.9% | +0.147 | +0.085 to +0.209 | $+176.65 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1647 vs market 0.1666 -> **model is sharper**

## 2:00 left (2663 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2472 | 61.0% | 59.6% | +0.014 | +0.000 to +0.029 | $+354.05 | PASSES |
| Lean (bet the side BTC is on now) | 2425 | 81.7% | 80.4% | +0.014 | -0.001 to +0.028 | $+331.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2015 | 20.7% | 19.6% | +0.011 | -0.003 to +0.026 | $+229.58 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 74 | 87.8% | 72.5% | +0.153 | +0.078 to +0.229 | $+113.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1277 -> **market is sharper**

## 1:00 left (2625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1924 | 49.2% | 46.2% | +0.029 | +0.016 to +0.043 | $+564.68 | PASSES |
| Lean (bet the side BTC is on now) | 1586 | 86.0% | 81.5% | +0.045 | +0.028 to +0.061 | $+711.16 | PASSES |
| Edge (model beats the ask by 3c+) | 2334 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+647.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2767, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2766, bias $-4.91, sd $39.08 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3162 | 1606 | 55% | 57% |
| 60%-70% | 2879 | 1740 | 65% | 71% |
| 70%-80% | 2378 | 1581 | 75% | 81% |
| 80%-90% | 4666 | 2070 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2724 | 12916 | 0.1557 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2772 (2724 with decision logging, v16+)
- Markets with a signal: 931
- Alerts attempted: 420 · delivered: 414 · delivery failed: 6
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 295 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 373 markets, would have won 248, +258.58 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 186 markets, would have won 145, +478.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 377/414 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2822 · valid comparisons: 2632
- Missing/untrusted: 54 sampling gaps (>6s hole or <20 samples), 128 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.69, typical gap $9.02, worst $359.05
- Coinbase would have named the wrong winner: 81/2632 (3.1%)
- Rounds settling within $10 of the target: 296, wrong winner 75 (25%)
- Rounds settling within $25 of the target: 737, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1283, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 414 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 295
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 420
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/414 | 212 | 0 | +128.50 |
| 10s | 190/414 | 224 | 0 | +96.76 |
| 20s | 163/414 | 251 | 0 | -4.08 |
| 30s | 119/414 | 295 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 257 · loops: 423985 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
