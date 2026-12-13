# polybot report

Updated 2026-12-13 01:11 UTC | 23250 checkpoints logged | 22043 graded | 4724 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4676 settled rounds observed · 694 alerts (683 delivered) · **178 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 110/4472 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 417
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1586 on 4676 rounds -> model sharper
3. **Simulated profit after fees:** -128.90 on 178 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.46 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 178 trades at the live 0.11 coefficient -144.17 · zero fee -32.35. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 315/683 · 10s 291/683 · 20s 248/683 · 30s 178/683
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 445 runs, stalls over 5s 41/734136 loops, longest BTC price gap 21.8s · checks with no market quote 1093/22978 (book fallback used 8553) · bad close samples 93 · undelivered alerts 11 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 178/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 178/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 418/682 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 178 tickets at every delay (right 78/178): 5s -177.67 · 10s -183.80 · 20s -175.40 · 30s -128.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 137, of which right 93/137. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4164 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4124 | 65.7% | 65.5% | +0.002 | -0.012 to +0.016 | $+101.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 4127 | 67.6% | 67.7% | -0.001 | -0.015 to +0.013 | $-21.56 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2083 | 45.1% | 38.1% | +0.070 | +0.051 to +0.090 | $+1466.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 818 | 63.3% | 50.5% | +0.128 | +0.096 to +0.161 | $+1048.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2049 vs market 0.2117 -> **model is sharper**

## 3:30 left (4419 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4367 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+872.29 | PASSES |
| Lean (bet the side BTC is on now) | 4373 | 72.4% | 71.8% | +0.007 | -0.006 to +0.020 | $+291.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2522 | 38.1% | 33.0% | +0.052 | +0.035 to +0.068 | $+1299.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 495 | 62.8% | 51.6% | +0.112 | +0.071 to +0.154 | $+556.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1886 -> **model is sharper**

## 3:00 left (4469 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4394 | 66.6% | 63.5% | +0.031 | +0.019 to +0.043 | $+1357.53 | PASSES |
| Lean (bet the side BTC is on now) | 4400 | 75.6% | 75.2% | +0.004 | -0.008 to +0.016 | $+175.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2823 | 32.5% | 28.2% | +0.043 | +0.029 to +0.058 | $+1215.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 85.9% | 72.1% | +0.138 | +0.085 to +0.191 | $+234.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1687 -> **model is sharper**

## 2:00 left (4516 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4190 | 61.7% | 59.4% | +0.023 | +0.012 to +0.034 | $+957.77 | PASSES |
| Lean (bet the side BTC is on now) | 4116 | 82.6% | 80.2% | +0.024 | +0.013 to +0.035 | $+978.56 | PASSES |
| Edge (model beats the ask by 3c+) | 3374 | 21.1% | 19.4% | +0.017 | +0.006 to +0.028 | $+576.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 113 | 91.2% | 73.2% | +0.180 | +0.127 to +0.233 | $+203.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1270 -> **market is sharper**

## 1:00 left (4475 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3315 | 49.4% | 46.3% | +0.031 | +0.021 to +0.041 | $+1027.40 | PASSES |
| Lean (bet the side BTC is on now) | 2731 | 87.0% | 81.5% | +0.055 | +0.042 to +0.067 | $+1498.94 | PASSES |
| Edge (model beats the ask by 3c+) | 3937 | 14.6% | 11.8% | +0.029 | +0.021 to +0.037 | $+1127.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0879 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4690, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4689, bias $-3.35, sd $34.32 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5408 | 2755 | 55% | 57% |
| 60%-70% | 4914 | 2970 | 65% | 70% |
| 70%-80% | 3947 | 2661 | 75% | 83% |
| 80%-90% | 7763 | 3526 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4676 | 21863 | 0.1545 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4724 (4676 with decision logging, v16+)
- Markets with a signal: 1452
- Alerts attempted: 694 · delivered: 683 · delivery failed: 11
- Simulated fills (quote available, size not verified): 178
- Expired alerts: 505 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 576 markets, would have won 392, +515.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 255 markets, would have won 205, +712.08 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 27 markets, would have won 19, +24.73 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 634/683 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4889 · valid comparisons: 4472
- Missing/untrusted: 93 sampling gaps (>6s hole or <20 samples), 286 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.36, typical gap $7.82, worst $359.05
- Coinbase would have named the wrong winner: 110/4472 (2.5%)
- Rounds settling within $10 of the target: 488, wrong winner 104 (21%)
- Rounds settling within $25 of the target: 1202, wrong winner 110 (9%)
- Rounds settling within $50 of the target: 2127, wrong winner 110 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 682 (goal: 300)
- Simulated paper trades: 178 · no-trade (expired/unconfirmed): 504
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 78/178 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -128.90 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 694
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 315/682 | 367 | 0 | +351.36 |
| 10s | 291/682 | 391 | 0 | +333.09 |
| 20s | 248/682 | 434 | 0 | +94.87 |
| 30s | 178/682 | 504 | 0 | -128.90 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 445 · loops: 734136 · loops over 5s: 41 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
