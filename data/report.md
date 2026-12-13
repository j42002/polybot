# polybot report

Updated 2026-12-13 02:08 UTC | 23302 checkpoints logged | 22086 graded | 4734 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4686 settled rounds observed · 697 alerts (686 delivered) · **180 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 110/4482 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 418
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1587 on 4686 rounds -> model sharper
3. **Simulated profit after fees:** -114.62 on 180 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.36 to +1.08
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 180 trades at the live 0.11 coefficient -130.02 · zero fee -17.25. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 318/686 · 10s 294/686 · 20s 251/686 · 30s 181/686
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 446 runs, stalls over 5s 41/735786 loops, longest BTC price gap 21.8s · checks with no market quote 1105/23030 (book fallback used 8568) · bad close samples 93 · undelivered alerts 11 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 180/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 180/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 420/684 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 180 tickets at every delay (right 80/180): 5s -161.15 · 10s -167.28 · 20s -160.81 · 30s -114.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 137, of which right 93/137. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4172 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4132 | 65.7% | 65.5% | +0.002 | -0.012 to +0.016 | $+94.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 4135 | 67.6% | 67.7% | -0.000 | -0.014 to +0.014 | $-9.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2090 | 45.2% | 38.1% | +0.071 | +0.052 to +0.090 | $+1480.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 820 | 63.4% | 50.5% | +0.129 | +0.097 to +0.161 | $+1057.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2118 -> **model is sharper**

## 3:30 left (4427 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4375 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+864.34 | PASSES |
| Lean (bet the side BTC is on now) | 4381 | 72.4% | 71.7% | +0.007 | -0.006 to +0.020 | $+296.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2528 | 38.1% | 33.0% | +0.052 | +0.035 to +0.068 | $+1306.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 495 | 62.8% | 51.6% | +0.112 | +0.071 to +0.154 | $+556.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1887 -> **model is sharper**

## 3:00 left (4477 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4402 | 66.5% | 63.5% | +0.030 | +0.018 to +0.042 | $+1335.89 | PASSES |
| Lean (bet the side BTC is on now) | 4408 | 75.6% | 75.2% | +0.004 | -0.008 to +0.016 | $+181.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2828 | 32.6% | 28.2% | +0.044 | +0.029 to +0.058 | $+1236.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 85.9% | 72.1% | +0.138 | +0.085 to +0.191 | $+234.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1689 -> **model is sharper**

## 2:00 left (4525 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4199 | 61.7% | 59.4% | +0.023 | +0.012 to +0.034 | $+969.38 | PASSES |
| Lean (bet the side BTC is on now) | 4125 | 82.6% | 80.2% | +0.024 | +0.013 to +0.035 | $+996.18 | PASSES |
| Edge (model beats the ask by 3c+) | 3378 | 21.1% | 19.4% | +0.017 | +0.006 to +0.028 | $+577.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 114 | 91.2% | 73.1% | +0.181 | +0.129 to +0.234 | $+206.41 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1270 -> **market is sharper**

## 1:00 left (4485 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3323 | 49.4% | 46.4% | +0.031 | +0.021 to +0.041 | $+1025.42 | PASSES |
| Lean (bet the side BTC is on now) | 2739 | 87.0% | 81.5% | +0.055 | +0.042 to +0.067 | $+1502.28 | PASSES |
| Edge (model beats the ask by 3c+) | 3944 | 14.7% | 11.8% | +0.029 | +0.021 to +0.037 | $+1135.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4700, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4699, bias $-3.33, sd $34.29 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5420 | 2763 | 55% | 57% |
| 60%-70% | 4927 | 2978 | 65% | 70% |
| 70%-80% | 3958 | 2668 | 75% | 83% |
| 80%-90% | 7770 | 3532 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4686 | 21906 | 0.1545 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4734 (4686 with decision logging, v16+)
- Markets with a signal: 1454
- Alerts attempted: 697 · delivered: 686 · delivery failed: 11
- Simulated fills (quote available, size not verified): 181
- Expired alerts: 505 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 576 markets, would have won 392, +515.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 256 markets, would have won 206, +715.46 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 27 markets, would have won 19, +24.73 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 637/686 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4900 · valid comparisons: 4482
- Missing/untrusted: 93 sampling gaps (>6s hole or <20 samples), 287 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.34, typical gap $7.82, worst $359.05
- Coinbase would have named the wrong winner: 110/4482 (2.5%)
- Rounds settling within $10 of the target: 491, wrong winner 104 (21%)
- Rounds settling within $25 of the target: 1208, wrong winner 110 (9%)
- Rounds settling within $50 of the target: 2137, wrong winner 110 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 684 (goal: 300)
- Simulated paper trades: 180 · no-trade (expired/unconfirmed): 504
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 80/180 = 44% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -114.62 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 697
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 317/684 | 367 | 0 | +367.88 |
| 10s | 293/684 | 391 | 0 | +349.61 |
| 20s | 250/684 | 434 | 0 | +109.46 |
| 30s | 180/684 | 504 | 0 | -114.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 446 · loops: 735786 · loops over 5s: 41 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
