# polybot report

Updated 2026-12-05 09:11 UTC | 13285 checkpoints logged | 12796 graded | 2711 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2663 settled rounds observed · 412 alerts (406 delivered) · **117 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2572 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 184
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1586 on 2663 rounds -> model sharper
3. **Simulated profit after fees:** -157.26 on 117 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.43 to +0.74
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 117 trades at the live 0.11 coefficient -167.26 · zero fee -94.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 199/406 · 10s 188/406 · 20s 161/406 · 30s 117/406
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 251 runs, stalls over 5s 20/414086 loops, longest BTC price gap 21.8s · checks with no market quote 392/13013 (book fallback used 5212) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 117/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 117/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 243/405 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 117 tickets at every delay (right 49/117): 5s -168.84 · 10s -174.08 · 20s -163.70 · 30s -157.26. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 81, of which right 56/81. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2438 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2426 | 67.1% | 65.5% | +0.015 | -0.003 to +0.034 | $+373.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 2429 | 67.9% | 67.8% | +0.001 | -0.017 to +0.020 | $+34.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1258 | 45.7% | 39.1% | +0.066 | +0.041 to +0.090 | $+826.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 524 | 62.8% | 51.0% | +0.118 | +0.077 to +0.159 | $+618.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2106 -> **model is sharper**

## 3:30 left (2584 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2563 | 65.8% | 64.4% | +0.015 | -0.002 to +0.031 | $+373.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 2569 | 72.7% | 71.7% | +0.009 | -0.007 to +0.026 | $+243.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1508 | 37.5% | 33.3% | +0.042 | +0.021 to +0.064 | $+634.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 291 | 59.8% | 50.7% | +0.090 | +0.035 to +0.146 | $+263.21 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1880 -> **model is sharper**

## 3:00 left (2605 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2573 | 67.5% | 64.1% | +0.034 | +0.019 to +0.050 | $+886.29 | PASSES |
| Lean (bet the side BTC is on now) | 2576 | 76.0% | 75.3% | +0.007 | -0.009 to +0.023 | $+175.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1665 | 31.8% | 28.8% | +0.030 | +0.012 to +0.049 | $+506.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 117 | 86.3% | 72.0% | +0.144 | +0.080 to +0.207 | $+168.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1661 -> **model is sharper**

## 2:00 left (2603 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2416 | 60.8% | 59.6% | +0.012 | -0.002 to +0.027 | $+298.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 2370 | 81.5% | 80.4% | +0.011 | -0.004 to +0.026 | $+261.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1966 | 20.5% | 19.5% | +0.011 | -0.004 to +0.025 | $+213.71 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 69 | 87.0% | 72.5% | +0.145 | +0.064 to +0.225 | $+99.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1281 -> **market is sharper**

## 1:00 left (2566 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1885 | 49.2% | 46.1% | +0.031 | +0.017 to +0.045 | $+577.93 | PASSES |
| Lean (bet the side BTC is on now) | 1549 | 85.9% | 81.4% | +0.045 | +0.028 to +0.062 | $+697.05 | PASSES |
| Edge (model beats the ask by 3c+) | 2283 | 14.5% | 11.7% | +0.028 | +0.017 to +0.038 | $+633.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2706, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2705, bias $-4.66, sd $37.29 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3070 | 1562 | 55% | 57% |
| 60%-70% | 2808 | 1697 | 65% | 71% |
| 70%-80% | 2326 | 1546 | 75% | 81% |
| 80%-90% | 4581 | 2027 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2663 | 12616 | 0.1557 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2711 (2663 with decision logging, v16+)
- Markets with a signal: 904
- Alerts attempted: 412 · delivered: 406 · delivery failed: 6
- Simulated fills (quote available, size not verified): 117
- Expired alerts: 289 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 359 markets, would have won 236, +225.81 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 181 markets, would have won 142, +472.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 369/406 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2756 · valid comparisons: 2572
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 123 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.74, typical gap $9.06, worst $359.05
- Coinbase would have named the wrong winner: 81/2572 (3.1%)
- Rounds settling within $10 of the target: 294, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 732, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1272, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 405 (goal: 300)
- Simulated paper trades: 117 · no-trade (expired/unconfirmed): 288
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/117 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -157.26 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 412
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 198/405 | 207 | 0 | +145.66 |
| 10s | 188/405 | 217 | 0 | +117.84 |
| 20s | 161/405 | 244 | 0 | +17.00 |
| 30s | 117/405 | 288 | 0 | -157.26 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 251 · loops: 414086 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
