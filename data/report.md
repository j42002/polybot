# polybot report

Updated 2026-12-05 13:55 UTC | 13548 checkpoints logged | 13052 graded | 2763 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2715 settled rounds observed · 420 alerts (414 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2623 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 188
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1586 on 2715 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/414 · 10s 190/414 · 20s 163/414 · 30s 119/414
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 256 runs, stalls over 5s 20/422335 loops, longest BTC price gap 21.8s · checks with no market quote 399/13276 (book fallback used 5321) · bad close samples 54 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 247/413 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2489 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2477 | 67.0% | 65.4% | +0.016 | -0.002 to +0.034 | $+388.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 2480 | 68.0% | 67.7% | +0.003 | -0.015 to +0.021 | $+77.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1286 | 45.7% | 39.1% | +0.066 | +0.042 to +0.091 | $+854.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 535 | 62.6% | 50.9% | +0.117 | +0.077 to +0.158 | $+628.60 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2106 -> **model is sharper**

## 3:30 left (2636 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2615 | 65.6% | 64.3% | +0.014 | -0.003 to +0.030 | $+353.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 2621 | 72.6% | 71.7% | +0.009 | -0.008 to +0.025 | $+232.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1538 | 37.5% | 33.4% | +0.041 | +0.020 to +0.062 | $+629.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 297 | 59.9% | 50.8% | +0.091 | +0.036 to +0.145 | $+270.25 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1849 vs market 0.1882 -> **model is sharper**

## 3:00 left (2657 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2624 | 67.5% | 64.0% | +0.035 | +0.020 to +0.051 | $+929.48 | PASSES |
| Lean (bet the side BTC is on now) | 2627 | 75.9% | 75.3% | +0.007 | -0.009 to +0.022 | $+171.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1705 | 32.0% | 28.8% | +0.032 | +0.013 to +0.051 | $+546.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 120 | 86.7% | 71.9% | +0.147 | +0.085 to +0.209 | $+176.65 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1664 -> **model is sharper**

## 2:00 left (2654 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2464 | 60.9% | 59.6% | +0.014 | -0.001 to +0.028 | $+335.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 2417 | 81.7% | 80.4% | +0.014 | -0.001 to +0.028 | $+327.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2008 | 20.7% | 19.6% | +0.012 | -0.003 to +0.026 | $+234.16 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 73 | 87.7% | 72.5% | +0.152 | +0.076 to +0.229 | $+111.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1278 -> **market is sharper**

## 1:00 left (2616 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1916 | 49.1% | 46.2% | +0.029 | +0.015 to +0.043 | $+557.34 | PASSES |
| Lean (bet the side BTC is on now) | 1579 | 85.9% | 81.5% | +0.044 | +0.028 to +0.061 | $+701.18 | PASSES |
| Edge (model beats the ask by 3c+) | 2327 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+642.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2758, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2757, bias $-4.90, sd $38.98 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3149 | 1599 | 55% | 57% |
| 60%-70% | 2867 | 1732 | 65% | 71% |
| 70%-80% | 2371 | 1574 | 75% | 81% |
| 80%-90% | 4654 | 2063 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2715 | 12872 | 0.1557 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2763 (2715 with decision logging, v16+)
- Markets with a signal: 925
- Alerts attempted: 420 · delivered: 414 · delivery failed: 6
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 295 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 368 markets, would have won 244, +248.18 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 186 markets, would have won 145, +478.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 1 markets, would have won 1, +2.13 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 377/414 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2811 · valid comparisons: 2623
- Missing/untrusted: 54 sampling gaps (>6s hole or <20 samples), 126 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.68, typical gap $9.03, worst $359.05
- Coinbase would have named the wrong winner: 81/2623 (3.1%)
- Rounds settling within $10 of the target: 296, wrong winner 75 (25%)
- Rounds settling within $25 of the target: 737, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1283, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 413 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 294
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
| 5s | 202/413 | 211 | 0 | +128.50 |
| 10s | 190/413 | 223 | 0 | +96.76 |
| 20s | 163/413 | 250 | 0 | -4.08 |
| 30s | 119/413 | 294 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 256 · loops: 422335 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
