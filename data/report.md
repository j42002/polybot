# polybot report

Updated 2026-12-13 05:56 UTC | 23509 checkpoints logged | 22280 graded | 4776 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4728 settled rounds observed · 704 alerts (693 delivered) · **184 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 110/4522 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 422
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1588 on 4728 rounds -> model sharper
3. **Simulated profit after fees:** -85.57 on 184 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.17 to +1.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 184 trades at the live 0.11 coefficient -101.30 · zero fee +13.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 323/693 · 10s 299/693 · 20s 256/693 · 30s 184/693
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 450 runs, stalls over 5s 41/742386 loops, longest BTC price gap 21.8s · checks with no market quote 1115/23237 (book fallback used 8642) · bad close samples 94 · undelivered alerts 11 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 184/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 184/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 426/692 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 184 tickets at every delay (right 83/184): 5s -142.14 · 10s -148.27 · 20s -141.72 · 30s -85.57. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 139, of which right 95/139. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4209 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4169 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+133.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 4172 | 67.7% | 67.6% | +0.001 | -0.013 to +0.015 | $+31.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2107 | 45.4% | 38.2% | +0.072 | +0.053 to +0.091 | $+1509.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 829 | 63.6% | 50.5% | +0.130 | +0.098 to +0.163 | $+1080.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2115 -> **model is sharper**

## 3:30 left (4466 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4414 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+875.99 | PASSES |
| Lean (bet the side BTC is on now) | 4420 | 72.5% | 71.7% | +0.008 | -0.005 to +0.020 | $+336.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2552 | 38.4% | 33.1% | +0.053 | +0.037 to +0.069 | $+1350.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 502 | 63.1% | 51.6% | +0.116 | +0.075 to +0.156 | $+580.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1886 -> **model is sharper**

## 3:00 left (4516 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4441 | 66.4% | 63.5% | +0.030 | +0.018 to +0.042 | $+1313.19 | PASSES |
| Lean (bet the side BTC is on now) | 4447 | 75.7% | 75.2% | +0.005 | -0.007 to +0.017 | $+223.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2849 | 32.7% | 28.3% | +0.044 | +0.030 to +0.059 | $+1263.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 172 | 85.5% | 72.0% | +0.135 | +0.082 to +0.188 | $+232.13 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1690 -> **model is sharper**

## 2:00 left (4565 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4238 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+981.19 | PASSES |
| Lean (bet the side BTC is on now) | 4163 | 82.6% | 80.1% | +0.024 | +0.013 to +0.035 | $+1011.26 | PASSES |
| Edge (model beats the ask by 3c+) | 3410 | 21.2% | 19.5% | +0.017 | +0.006 to +0.028 | $+589.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 118 | 91.5% | 73.1% | +0.185 | +0.134 to +0.236 | $+218.01 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1270 -> **market is sharper**

## 1:00 left (4524 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3357 | 49.4% | 46.3% | +0.030 | +0.020 to +0.041 | $+1023.11 | PASSES |
| Lean (bet the side BTC is on now) | 2768 | 87.0% | 81.5% | +0.055 | +0.043 to +0.067 | $+1522.43 | PASSES |
| Edge (model beats the ask by 3c+) | 3979 | 14.8% | 11.8% | +0.030 | +0.022 to +0.037 | $+1175.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4742, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4741, bias $-3.26, sd $34.16 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5477 | 2789 | 55% | 57% |
| 60%-70% | 4970 | 3008 | 65% | 70% |
| 70%-80% | 3986 | 2687 | 75% | 83% |
| 80%-90% | 7836 | 3566 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4728 | 22100 | 0.1544 | 0.1588 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4776 (4728 with decision logging, v16+)
- Markets with a signal: 1471
- Alerts attempted: 704 · delivered: 693 · delivery failed: 11
- Simulated fills (quote available, size not verified): 184
- Expired alerts: 509 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 584 markets, would have won 399, +537.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 260 markets, would have won 209, +722.65 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 27 markets, would have won 19, +24.73 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 644/693 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4944 · valid comparisons: 4522
- Missing/untrusted: 94 sampling gaps (>6s hole or <20 samples), 290 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.27, typical gap $7.83, worst $359.05
- Coinbase would have named the wrong winner: 110/4522 (2.4%)
- Rounds settling within $10 of the target: 498, wrong winner 104 (21%)
- Rounds settling within $25 of the target: 1229, wrong winner 110 (9%)
- Rounds settling within $50 of the target: 2175, wrong winner 110 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 692 (goal: 300)
- Simulated paper trades: 184 · no-trade (expired/unconfirmed): 508
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/184 = 45% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -85.57 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 704
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 323/692 | 369 | 0 | +418.67 |
| 10s | 299/692 | 393 | 0 | +400.40 |
| 20s | 256/692 | 436 | 0 | +160.33 |
| 30s | 184/692 | 508 | 0 | -85.57 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 450 · loops: 742386 · loops over 5s: 41 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
