# polybot report

Updated 2026-12-05 15:49 UTC | 13651 checkpoints logged | 13151 graded | 2783 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2735 settled rounds observed · 424 alerts (418 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 82/2643 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 190
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1585 on 2735 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/418 · 10s 190/418 · 20s 163/418 · 30s 119/418
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 258 runs, stalls over 5s 20/425635 loops, longest BTC price gap 21.8s · checks with no market quote 405/13379 (book fallback used 5365) · bad close samples 54 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 249/417 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2508 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2496 | 66.9% | 65.4% | +0.015 | -0.003 to +0.033 | $+384.64 | NO EDGE |
| Lean (bet the side BTC is on now) | 2499 | 68.0% | 67.7% | +0.003 | -0.015 to +0.021 | $+83.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1296 | 45.7% | 39.1% | +0.066 | +0.042 to +0.090 | $+856.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 542 | 62.4% | 50.8% | +0.116 | +0.075 to +0.156 | $+627.49 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2107 -> **model is sharper**

## 3:30 left (2656 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2635 | 65.7% | 64.2% | +0.014 | -0.002 to +0.031 | $+376.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2641 | 72.6% | 71.6% | +0.010 | -0.007 to +0.026 | $+258.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1551 | 37.5% | 33.4% | +0.041 | +0.020 to +0.062 | $+640.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 301 | 60.5% | 51.0% | +0.095 | +0.041 to +0.149 | $+286.24 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1848 vs market 0.1882 -> **model is sharper**

## 3:00 left (2677 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2644 | 67.5% | 63.9% | +0.035 | +0.020 to +0.051 | $+933.07 | PASSES |
| Lean (bet the side BTC is on now) | 2647 | 76.0% | 75.2% | +0.008 | -0.008 to +0.023 | $+205.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1716 | 31.9% | 28.8% | +0.031 | +0.013 to +0.050 | $+536.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 120 | 86.7% | 71.9% | +0.147 | +0.085 to +0.209 | $+176.65 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1664 -> **model is sharper**

## 2:00 left (2674 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2483 | 61.1% | 59.7% | +0.014 | +0.000 to +0.028 | $+353.03 | PASSES |
| Lean (bet the side BTC is on now) | 2436 | 81.8% | 80.4% | +0.014 | -0.001 to +0.028 | $+339.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2023 | 20.8% | 19.6% | +0.012 | -0.003 to +0.026 | $+235.63 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 76 | 88.2% | 72.4% | +0.157 | +0.084 to +0.231 | $+119.66 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1275 -> **market is sharper**

## 1:00 left (2636 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1931 | 49.2% | 46.2% | +0.030 | +0.016 to +0.043 | $+571.93 | PASSES |
| Lean (bet the side BTC is on now) | 1591 | 85.9% | 81.5% | +0.044 | +0.028 to +0.061 | $+702.73 | PASSES |
| Edge (model beats the ask by 3c+) | 2343 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+649.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0845 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2778, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2777, bias $-4.98, sd $39.13 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3179 | 1615 | 55% | 57% |
| 60%-70% | 2894 | 1749 | 65% | 71% |
| 70%-80% | 2383 | 1585 | 75% | 81% |
| 80%-90% | 4684 | 2079 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2735 | 12971 | 0.1556 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2783 (2735 with decision logging, v16+)
- Markets with a signal: 937
- Alerts attempted: 424 · delivered: 418 · delivery failed: 6
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 299 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 373 markets, would have won 248, +258.58 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 190 markets, would have won 149, +497.14 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 380/418 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2833 · valid comparisons: 2643
- Missing/untrusted: 54 sampling gaps (>6s hole or <20 samples), 128 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.69, typical gap $9.00, worst $359.05
- Coinbase would have named the wrong winner: 82/2643 (3.1%)
- Rounds settling within $10 of the target: 297, wrong winner 76 (26%)
- Rounds settling within $25 of the target: 739, wrong winner 82 (11%)
- Rounds settling within $50 of the target: 1286, wrong winner 82 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 417 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 298
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 424
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/417 | 215 | 0 | +128.50 |
| 10s | 190/417 | 227 | 0 | +96.76 |
| 20s | 163/417 | 254 | 0 | -4.08 |
| 30s | 119/417 | 298 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 258 · loops: 425635 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
