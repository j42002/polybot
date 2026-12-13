# polybot report

Updated 2026-12-13 04:02 UTC | 23406 checkpoints logged | 22180 graded | 4755 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4707 settled rounds observed · 701 alerts (690 delivered) · **182 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 110/4502 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 420
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1587 on 4707 rounds -> model sharper
3. **Simulated profit after fees:** -103.52 on 182 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.29 to +1.15
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 182 trades at the live 0.11 coefficient -119.10 · zero fee -4.99. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 321/690 · 10s 297/690 · 20s 254/690 · 30s 182/690
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 448 runs, stalls over 5s 41/739086 loops, longest BTC price gap 21.8s · checks with no market quote 1112/23134 (book fallback used 8608) · bad close samples 93 · undelivered alerts 11 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 182/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 182/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 424/689 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 182 tickets at every delay (right 81/182): 5s -157.30 · 10s -163.43 · 20s -156.88 · 30s -103.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 139, of which right 95/139. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4189 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4149 | 65.7% | 65.5% | +0.002 | -0.012 to +0.016 | $+101.37 | NO EDGE |
| Lean (bet the side BTC is on now) | 4152 | 67.7% | 67.7% | +0.000 | -0.014 to +0.014 | $+0.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2098 | 45.3% | 38.2% | +0.071 | +0.052 to +0.090 | $+1492.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 824 | 63.5% | 50.5% | +0.129 | +0.097 to +0.162 | $+1066.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2118 -> **model is sharper**

## 3:30 left (4446 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4394 | 66.4% | 64.3% | +0.020 | +0.008 to +0.033 | $+893.81 | PASSES |
| Lean (bet the side BTC is on now) | 4400 | 72.4% | 71.7% | +0.007 | -0.006 to +0.019 | $+293.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2542 | 38.3% | 33.0% | +0.053 | +0.036 to +0.069 | $+1339.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 499 | 63.1% | 51.6% | +0.116 | +0.075 to +0.157 | $+576.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1886 -> **model is sharper**

## 3:00 left (4496 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4421 | 66.5% | 63.5% | +0.030 | +0.018 to +0.042 | $+1328.87 | PASSES |
| Lean (bet the side BTC is on now) | 4427 | 75.7% | 75.2% | +0.005 | -0.007 to +0.017 | $+205.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2837 | 32.6% | 28.3% | +0.044 | +0.029 to +0.058 | $+1243.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 85.9% | 72.1% | +0.138 | +0.085 to +0.191 | $+234.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1688 -> **model is sharper**

## 2:00 left (4545 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4218 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+982.00 | PASSES |
| Lean (bet the side BTC is on now) | 4144 | 82.6% | 80.1% | +0.024 | +0.013 to +0.035 | $+1012.12 | PASSES |
| Edge (model beats the ask by 3c+) | 3395 | 21.2% | 19.5% | +0.017 | +0.006 to +0.028 | $+583.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 115 | 91.3% | 73.1% | +0.182 | +0.130 to +0.234 | $+209.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1269 -> **market is sharper**

## 1:00 left (4504 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3338 | 49.4% | 46.4% | +0.031 | +0.020 to +0.041 | $+1027.50 | PASSES |
| Lean (bet the side BTC is on now) | 2753 | 87.1% | 81.5% | +0.056 | +0.043 to +0.068 | $+1528.52 | PASSES |
| Edge (model beats the ask by 3c+) | 3959 | 14.7% | 11.8% | +0.029 | +0.021 to +0.037 | $+1141.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0806 vs market 0.0879 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4721, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4720, bias $-3.30, sd $34.22 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5446 | 2776 | 55% | 57% |
| 60%-70% | 4949 | 2993 | 65% | 70% |
| 70%-80% | 3972 | 2679 | 75% | 83% |
| 80%-90% | 7802 | 3548 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4707 | 22000 | 0.1544 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4755 (4707 with decision logging, v16+)
- Markets with a signal: 1462
- Alerts attempted: 701 · delivered: 690 · delivery failed: 11
- Simulated fills (quote available, size not verified): 182
- Expired alerts: 508 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 579 markets, would have won 395, +528.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 257 markets, would have won 207, +719.33 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 27 markets, would have won 19, +24.73 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 641/690 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4922 · valid comparisons: 4502
- Missing/untrusted: 93 sampling gaps (>6s hole or <20 samples), 289 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.31, typical gap $7.82, worst $359.05
- Coinbase would have named the wrong winner: 110/4502 (2.4%)
- Rounds settling within $10 of the target: 493, wrong winner 104 (21%)
- Rounds settling within $25 of the target: 1220, wrong winner 110 (9%)
- Rounds settling within $50 of the target: 2156, wrong winner 110 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 689 (goal: 300)
- Simulated paper trades: 182 · no-trade (expired/unconfirmed): 507
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 81/182 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -103.52 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 701
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 321/689 | 368 | 0 | +403.51 |
| 10s | 297/689 | 392 | 0 | +385.24 |
| 20s | 254/689 | 435 | 0 | +145.17 |
| 30s | 182/689 | 507 | 0 | -103.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 448 · loops: 739086 · loops over 5s: 41 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
