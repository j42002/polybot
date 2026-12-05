# polybot report

Updated 2026-12-05 12:02 UTC | 13441 checkpoints logged | 12950 graded | 2742 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2694 settled rounds observed · 416 alerts (410 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2602 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 187
2. **Model vs market accuracy (Brier, lower is better):** model 0.1555 vs market 0.1583 on 2694 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 201/410 · 10s 190/410 · 20s 163/410 · 30s 119/410
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 254 runs, stalls over 5s 20/419036 loops, longest BTC price gap 21.8s · checks with no market quote 394/13169 (book fallback used 5277) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 244/410 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 82, of which right 56/82. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2469 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2457 | 67.0% | 65.5% | +0.015 | -0.003 to +0.033 | $+378.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 2460 | 68.1% | 67.8% | +0.003 | -0.015 to +0.021 | $+75.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1276 | 45.5% | 39.1% | +0.064 | +0.040 to +0.089 | $+820.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 531 | 62.5% | 50.9% | +0.116 | +0.075 to +0.157 | $+615.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2100 -> **model is sharper**

## 3:30 left (2615 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2594 | 65.8% | 64.3% | +0.015 | -0.002 to +0.031 | $+379.48 | NO EDGE |
| Lean (bet the side BTC is on now) | 2600 | 72.7% | 71.7% | +0.009 | -0.007 to +0.026 | $+243.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1526 | 37.4% | 33.3% | +0.041 | +0.020 to +0.062 | $+627.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 295 | 60.0% | 50.8% | +0.092 | +0.038 to +0.147 | $+272.40 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1878 -> **model is sharper**

## 3:00 left (2636 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2603 | 67.6% | 64.0% | +0.035 | +0.020 to +0.051 | $+922.20 | PASSES |
| Lean (bet the side BTC is on now) | 2606 | 76.0% | 75.3% | +0.007 | -0.009 to +0.023 | $+181.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1688 | 31.9% | 28.8% | +0.031 | +0.012 to +0.050 | $+525.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 118 | 86.4% | 71.9% | +0.146 | +0.083 to +0.209 | $+171.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1660 -> **model is sharper**

## 2:00 left (2634 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2444 | 60.8% | 59.5% | +0.013 | -0.001 to +0.027 | $+318.29 | NO EDGE |
| Lean (bet the side BTC is on now) | 2397 | 81.7% | 80.4% | +0.013 | -0.002 to +0.028 | $+311.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1992 | 20.5% | 19.4% | +0.011 | -0.003 to +0.025 | $+218.83 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 69 | 87.0% | 72.5% | +0.145 | +0.064 to +0.225 | $+99.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1278 -> **market is sharper**

## 1:00 left (2596 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1902 | 49.1% | 46.2% | +0.029 | +0.015 to +0.043 | $+549.80 | PASSES |
| Lean (bet the side BTC is on now) | 1565 | 85.9% | 81.5% | +0.044 | +0.027 to +0.061 | $+688.79 | PASSES |
| Edge (model beats the ask by 3c+) | 2310 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+640.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0849 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2737, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2736, bias $-4.76, sd $38.87 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3114 | 1581 | 55% | 57% |
| 60%-70% | 2843 | 1717 | 65% | 71% |
| 70%-80% | 2352 | 1563 | 75% | 81% |
| 80%-90% | 4630 | 2048 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2694 | 12770 | 0.1555 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2742 (2694 with decision logging, v16+)
- Markets with a signal: 916
- Alerts attempted: 416 · delivered: 410 · delivery failed: 6
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 291 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 362 markets, would have won 239, +239.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 184 markets, would have won 144, +478.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 1 markets, would have won 1, +2.13 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 373/410 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2789 · valid comparisons: 2602
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 126 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.70, typical gap $9.05, worst $359.05
- Coinbase would have named the wrong winner: 81/2602 (3.1%)
- Rounds settling within $10 of the target: 296, wrong winner 75 (25%)
- Rounds settling within $25 of the target: 735, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1280, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 410 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 291
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 416
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 201/410 | 209 | 0 | +114.07 |
| 10s | 190/410 | 220 | 0 | +96.76 |
| 20s | 163/410 | 247 | 0 | -4.08 |
| 30s | 119/410 | 291 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 254 · loops: 419036 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
