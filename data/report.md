# polybot report

Updated 2026-12-12 23:17 UTC | 23147 checkpoints logged | 21940 graded | 4703 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4655 settled rounds observed · 690 alerts (680 delivered) · **178 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 108/4452 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 415
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1585 on 4655 rounds -> model sharper
3. **Simulated profit after fees:** -128.90 on 178 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.46 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 178 trades at the live 0.11 coefficient -144.17 · zero fee -32.35. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 313/680 · 10s 290/680 · 20s 247/680 · 30s 178/680
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 443 runs, stalls over 5s 40/730840 loops, longest BTC price gap 21.8s · checks with no market quote 1093/22875 (book fallback used 8526) · bad close samples 92 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 178/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 178/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 416/679 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 178 tickets at every delay (right 78/178): 5s -177.67 · 10s -183.80 · 20s -175.40 · 30s -128.90. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 135, of which right 92/135. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4143 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4103 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+128.18 | NO EDGE |
| Lean (bet the side BTC is on now) | 4106 | 67.7% | 67.7% | +0.000 | -0.014 to +0.014 | $+13.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2075 | 45.1% | 38.1% | +0.070 | +0.051 to +0.090 | $+1459.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 814 | 63.3% | 50.5% | +0.128 | +0.095 to +0.160 | $+1040.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2115 -> **model is sharper**

## 3:30 left (4398 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4346 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+865.49 | PASSES |
| Lean (bet the side BTC is on now) | 4352 | 72.4% | 71.8% | +0.007 | -0.006 to +0.019 | $+282.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2514 | 38.1% | 32.9% | +0.052 | +0.035 to +0.068 | $+1297.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 492 | 62.8% | 51.5% | +0.113 | +0.071 to +0.154 | $+554.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1886 -> **model is sharper**

## 3:00 left (4448 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4373 | 66.6% | 63.5% | +0.031 | +0.019 to +0.043 | $+1364.23 | PASSES |
| Lean (bet the side BTC is on now) | 4379 | 75.7% | 75.3% | +0.004 | -0.008 to +0.016 | $+179.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2813 | 32.5% | 28.2% | +0.043 | +0.029 to +0.058 | $+1212.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 85.9% | 72.1% | +0.138 | +0.085 to +0.191 | $+234.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1686 -> **model is sharper**

## 2:00 left (4496 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4170 | 61.7% | 59.4% | +0.023 | +0.012 to +0.034 | $+945.75 | PASSES |
| Lean (bet the side BTC is on now) | 4097 | 82.6% | 80.2% | +0.023 | +0.012 to +0.034 | $+959.31 | PASSES |
| Edge (model beats the ask by 3c+) | 3357 | 21.0% | 19.3% | +0.017 | +0.005 to +0.028 | $+554.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 112 | 91.1% | 73.2% | +0.179 | +0.125 to +0.232 | $+200.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1269 vs market 0.1267 -> **market is sharper**

## 1:00 left (4455 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3297 | 49.4% | 46.2% | +0.032 | +0.021 to +0.042 | $+1043.58 | PASSES |
| Lean (bet the side BTC is on now) | 2713 | 87.1% | 81.5% | +0.055 | +0.043 to +0.068 | $+1501.08 | PASSES |
| Edge (model beats the ask by 3c+) | 3921 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1123.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0805 vs market 0.0878 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4669, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4668, bias $-3.36, sd $34.39 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5372 | 2737 | 55% | 57% |
| 60%-70% | 4883 | 2952 | 65% | 70% |
| 70%-80% | 3933 | 2649 | 75% | 83% |
| 80%-90% | 7741 | 3514 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4655 | 21760 | 0.1543 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4703 (4655 with decision logging, v16+)
- Markets with a signal: 1444
- Alerts attempted: 690 · delivered: 680 · delivery failed: 10
- Simulated fills (quote available, size not verified): 178
- Expired alerts: 502 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 575 markets, would have won 391, +512.74 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 253 markets, would have won 203, +704.33 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 631/680 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4867 · valid comparisons: 4452
- Missing/untrusted: 92 sampling gaps (>6s hole or <20 samples), 285 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.39, typical gap $7.83, worst $359.05
- Coinbase would have named the wrong winner: 108/4452 (2.4%)
- Rounds settling within $10 of the target: 479, wrong winner 102 (21%)
- Rounds settling within $25 of the target: 1188, wrong winner 108 (9%)
- Rounds settling within $50 of the target: 2110, wrong winner 108 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 679 (goal: 300)
- Simulated paper trades: 178 · no-trade (expired/unconfirmed): 501
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 78/178 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -128.90 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 690
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 313/679 | 366 | 0 | +344.59 |
| 10s | 290/679 | 389 | 0 | +315.92 |
| 20s | 247/679 | 432 | 0 | +77.70 |
| 30s | 178/679 | 501 | 0 | -128.90 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 443 · loops: 730840 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
