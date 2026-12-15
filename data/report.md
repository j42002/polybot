# polybot report

Updated 2026-12-15 11:04 UTC | 26435 checkpoints logged | 25125 graded | 5374 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5326 settled rounds observed · 756 alerts (741 delivered) · **194 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5091 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 469
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1581 on 5326 rounds -> model sharper
3. **Simulated profit after fees:** -147.35 on 194 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.41 to +0.90
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 194 trades at the live 0.11 coefficient -164.02 · zero fee -41.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 358/741 · 10s 328/741 · 20s 281/741 · 30s 194/741
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 506 runs, stalls over 5s 50/834760 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26163 (book fallback used 9847) · bad close samples 106 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 194/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 194/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 453/740 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 194 tickets at every delay (right 85/194): 5s -203.53 · 10s -209.72 · 20s -203.31 · 30s -147.35. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 164, of which right 113/164. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4773 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4733 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+336.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 4736 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+41.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2345 | 44.6% | 38.1% | +0.065 | +0.047 to +0.083 | $+1524.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 900 | 63.6% | 50.7% | +0.129 | +0.098 to +0.160 | $+1158.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (5037 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4985 | 66.4% | 64.5% | +0.019 | +0.007 to +0.031 | $+953.43 | PASSES |
| Lean (bet the side BTC is on now) | 4991 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+356.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2860 | 37.2% | 32.7% | +0.045 | +0.030 to +0.061 | $+1299.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 552 | 62.5% | 51.4% | +0.111 | +0.072 to +0.150 | $+611.07 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1874 -> **model is sharper**

## 3:00 left (5090 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5013 | 66.3% | 63.5% | +0.028 | +0.016 to +0.039 | $+1391.79 | PASSES |
| Lean (bet the side BTC is on now) | 5020 | 75.8% | 75.3% | +0.005 | -0.006 to +0.016 | $+256.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3204 | 32.3% | 28.1% | +0.042 | +0.029 to +0.056 | $+1352.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1686 -> **model is sharper**

## 2:00 left (5134 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4784 | 61.7% | 59.6% | +0.022 | +0.012 to +0.032 | $+1047.93 | PASSES |
| Lean (bet the side BTC is on now) | 4704 | 82.5% | 80.2% | +0.023 | +0.013 to +0.033 | $+1083.87 | PASSES |
| Edge (model beats the ask by 3c+) | 3836 | 21.0% | 19.4% | +0.016 | +0.006 to +0.026 | $+617.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 91.7% | 73.1% | +0.186 | +0.138 to +0.234 | $+247.58 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1270 -> **market is sharper**

## 1:00 left (5091 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3776 | 49.6% | 46.5% | +0.031 | +0.021 to +0.040 | $+1154.90 | PASSES |
| Lean (bet the side BTC is on now) | 3125 | 86.9% | 81.8% | +0.051 | +0.040 to +0.063 | $+1601.03 | PASSES |
| Edge (model beats the ask by 3c+) | 4483 | 14.7% | 11.7% | +0.029 | +0.022 to +0.037 | $+1319.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5340, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5339, bias $-2.83, sd $32.79 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6150 | 3129 | 55% | 57% |
| 60%-70% | 5649 | 3398 | 65% | 70% |
| 70%-80% | 4492 | 3026 | 75% | 83% |
| 80%-90% | 8823 | 4012 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5326 | 24945 | 0.1543 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5374 (5326 with decision logging, v16+)
- Markets with a signal: 1612
- Alerts attempted: 756 · delivered: 741 · delivery failed: 15
- Simulated fills (quote available, size not verified): 194
- Expired alerts: 547 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 652 markets, would have won 442, +569.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 283 markets, would have won 227, +775.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 690/741 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5560 · valid comparisons: 5091
- Missing/untrusted: 106 sampling gaps (>6s hole or <20 samples), 325 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.84, typical gap $7.54, worst $359.05
- Coinbase would have named the wrong winner: 120/5091 (2.4%)
- Rounds settling within $10 of the target: 571, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1404, wrong winner 120 (9%)
- Rounds settling within $50 of the target: 2493, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 740 (goal: 300)
- Simulated paper trades: 194 · no-trade (expired/unconfirmed): 546
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/194 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -147.35 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 756
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 358/740 | 382 | 0 | +478.20 |
| 10s | 328/740 | 412 | 0 | +432.48 |
| 20s | 281/740 | 459 | 0 | +187.58 |
| 30s | 194/740 | 546 | 0 | -147.35 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 506 · loops: 834760 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
