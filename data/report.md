# polybot report

Updated 2026-12-15 14:51 UTC | 26644 checkpoints logged | 25332 graded | 5417 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5369 settled rounds observed · 760 alerts (745 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5131 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 473
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1581 on 5369 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 361/745 · 10s 330/745 · 20s 282/745 · 30s 194/745
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 510 runs, stalls over 5s 50/841360 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26372 (book fallback used 9945) · bad close samples 107 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 456/744 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 167, of which right 116/167. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4815 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4775 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+331.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 4778 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+31.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2366 | 44.5% | 38.1% | +0.065 | +0.047 to +0.083 | $+1532.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 909 | 63.5% | 50.7% | +0.128 | +0.097 to +0.158 | $+1160.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (5079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5027 | 66.3% | 64.5% | +0.018 | +0.006 to +0.030 | $+923.54 | PASSES |
| Lean (bet the side BTC is on now) | 5033 | 72.7% | 71.9% | +0.007 | -0.005 to +0.019 | $+367.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2880 | 37.2% | 32.6% | +0.045 | +0.030 to +0.061 | $+1304.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 554 | 62.6% | 51.4% | +0.112 | +0.073 to +0.152 | $+622.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1875 -> **model is sharper**

## 3:00 left (5132 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5055 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1413.50 | PASSES |
| Lean (bet the side BTC is on now) | 5062 | 75.9% | 75.3% | +0.006 | -0.006 to +0.017 | $+286.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3231 | 32.3% | 28.1% | +0.042 | +0.028 to +0.056 | $+1355.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 186 | 83.9% | 72.1% | +0.117 | +0.064 to +0.171 | $+218.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1685 -> **model is sharper**

## 2:00 left (5175 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4824 | 61.7% | 59.6% | +0.021 | +0.011 to +0.031 | $+1031.69 | PASSES |
| Lean (bet the side BTC is on now) | 4744 | 82.5% | 80.3% | +0.023 | +0.012 to +0.033 | $+1074.22 | PASSES |
| Edge (model beats the ask by 3c+) | 3864 | 21.0% | 19.4% | +0.016 | +0.006 to +0.026 | $+623.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 134 | 91.8% | 73.1% | +0.187 | +0.139 to +0.234 | $+250.19 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1271 -> **market is sharper**

## 1:00 left (5131 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3806 | 49.6% | 46.5% | +0.031 | +0.021 to +0.040 | $+1166.96 | PASSES |
| Lean (bet the side BTC is on now) | 3152 | 86.8% | 81.7% | +0.051 | +0.039 to +0.062 | $+1603.20 | PASSES |
| Edge (model beats the ask by 3c+) | 4520 | 14.7% | 11.7% | +0.029 | +0.022 to +0.037 | $+1329.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0813 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5383, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5382, bias $-2.83, sd $32.78 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6205 | 3160 | 55% | 57% |
| 60%-70% | 5704 | 3431 | 65% | 70% |
| 70%-80% | 4528 | 3052 | 75% | 83% |
| 80%-90% | 8884 | 4043 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5369 | 25152 | 0.1544 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5417 (5369 with decision logging, v16+)
- Markets with a signal: 1625
- Alerts attempted: 760 · delivered: 745 · delivery failed: 15
- Simulated fills (quote available, size not verified): 194
- Expired alerts: 551 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 660 markets, would have won 447, +576.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 284 markets, would have won 228, +778.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 694/745 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5604 · valid comparisons: 5131
- Missing/untrusted: 107 sampling gaps (>6s hole or <20 samples), 328 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.82, typical gap $7.52, worst $359.05
- Coinbase would have named the wrong winner: 120/5131 (2.3%)
- Rounds settling within $10 of the target: 577, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1418, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2517, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 744 (goal: 300)
- Simulated paper trades: 194 · no-trade (expired/unconfirmed): 550
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/194 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -147.35 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 760
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 361/744 | 383 | 0 | +513.76 |
| 10s | 330/744 | 414 | 0 | +459.62 |
| 20s | 282/744 | 462 | 0 | +202.01 |
| 30s | 194/744 | 550 | 0 | -147.35 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 510 · loops: 841360 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
