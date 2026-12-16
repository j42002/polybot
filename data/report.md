# polybot report

Updated 2026-12-16 03:12 UTC | 27222 checkpoints logged | 25910 graded | 5536 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5488 settled rounds observed · 775 alerts (759 delivered) · **198 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5243 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 504
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1582 on 5488 rounds -> model sharper
3. **Simulated profit after fees:** -130.55 on 198 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.29 to +0.97
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 198 trades at the live 0.11 coefficient -147.52 · zero fee -23.14. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 372/759 · 10s 340/759 · 20s 290/759 · 30s 198/759
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 523 runs, stalls over 5s 53/862801 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26950 (book fallback used 10200) · bad close samples 110 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 198/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 198/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 467/758 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 198 tickets at every delay (right 88/198): 5s -186.73 · 10s -192.92 · 20s -186.51 · 30s -130.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 174, of which right 121/174. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4932 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4892 | 66.1% | 65.6% | +0.004 | -0.009 to +0.017 | $+210.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 4895 | 67.9% | 67.9% | -0.000 | -0.013 to +0.013 | $-2.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2431 | 44.7% | 38.0% | +0.067 | +0.049 to +0.085 | $+1632.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 935 | 64.0% | 50.6% | +0.133 | +0.103 to +0.164 | $+1246.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2099 -> **model is sharper**

## 3:30 left (5197 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5145 | 66.4% | 64.6% | +0.018 | +0.006 to +0.030 | $+938.64 | PASSES |
| Lean (bet the side BTC is on now) | 5151 | 72.7% | 72.0% | +0.007 | -0.005 to +0.019 | $+375.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2954 | 37.0% | 32.5% | +0.045 | +0.030 to +0.061 | $+1343.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 559 | 63.0% | 51.4% | +0.116 | +0.077 to +0.155 | $+647.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5249 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5170 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1397.82 | PASSES |
| Lean (bet the side BTC is on now) | 5177 | 75.9% | 75.4% | +0.005 | -0.006 to +0.016 | $+255.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3308 | 32.0% | 27.9% | +0.041 | +0.027 to +0.054 | $+1343.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1685 -> **model is sharper**

## 2:00 left (5289 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4929 | 61.8% | 59.7% | +0.021 | +0.011 to +0.031 | $+1048.32 | PASSES |
| Lean (bet the side BTC is on now) | 4846 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1072.83 | PASSES |
| Edge (model beats the ask by 3c+) | 3946 | 21.0% | 19.3% | +0.017 | +0.007 to +0.027 | $+662.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 92.0% | 73.1% | +0.189 | +0.143 to +0.235 | $+261.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1272 -> **market is sharper**

## 1:00 left (5243 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3895 | 49.4% | 46.4% | +0.030 | +0.020 to +0.039 | $+1156.69 | PASSES |
| Lean (bet the side BTC is on now) | 3223 | 86.8% | 81.8% | +0.050 | +0.038 to +0.061 | $+1603.75 | PASSES |
| Edge (model beats the ask by 3c+) | 4621 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1386.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5502, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5501, bias $-2.76, sd $32.72 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6338 | 3226 | 55% | 57% |
| 60%-70% | 5831 | 3504 | 65% | 70% |
| 70%-80% | 4639 | 3129 | 75% | 83% |
| 80%-90% | 9091 | 4134 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5488 | 25730 | 0.1545 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5536 (5488 with decision logging, v16+)
- Markets with a signal: 1658
- Alerts attempted: 775 · delivered: 759 · delivery failed: 16
- Simulated fills (quote available, size not verified): 198
- Expired alerts: 561 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 674 markets, would have won 459, +619.63 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 290 markets, would have won 234, +807.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 708/759 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5747 · valid comparisons: 5243
- Missing/untrusted: 110 sampling gaps (>6s hole or <20 samples), 356 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.78, typical gap $7.45, worst $359.05
- Coinbase would have named the wrong winner: 120/5243 (2.3%)
- Rounds settling within $10 of the target: 587, wrong winner 114 (19%)
- Rounds settling within $25 of the target: 1439, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2554, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 758 (goal: 300)
- Simulated paper trades: 198 · no-trade (expired/unconfirmed): 560
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 88/198 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -130.55 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 775
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 372/758 | 386 | 0 | +568.04 |
| 10s | 340/758 | 418 | 0 | +501.19 |
| 20s | 290/758 | 468 | 0 | +245.28 |
| 30s | 198/758 | 560 | 0 | -130.55 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 523 · loops: 862801 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
