# polybot report

Updated 2026-12-14 20:50 UTC | 25654 checkpoints logged | 24344 graded | 5213 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5165 settled rounds observed · 745 alerts (730 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4939 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 456
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 5165 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 350/730 · 10s 321/730 · 20s 275/730 · 30s 192/730
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 491 runs, stalls over 5s 50/810010 loops, longest BTC price gap 21.8s · checks with no market quote 1197/25382 (book fallback used 9510) · bad close samples 103 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 446/729 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 158, of which right 108/158. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4615 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4575 | 66.0% | 65.6% | +0.004 | -0.009 to +0.018 | $+197.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 4578 | 67.9% | 67.8% | +0.001 | -0.013 to +0.014 | $+31.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2282 | 44.9% | 38.1% | +0.068 | +0.050 to +0.086 | $+1547.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 879 | 63.5% | 50.7% | +0.128 | +0.097 to +0.159 | $+1127.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2103 -> **model is sharper**

## 3:30 left (4879 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4827 | 66.3% | 64.4% | +0.019 | +0.007 to +0.031 | $+910.30 | PASSES |
| Lean (bet the side BTC is on now) | 4833 | 72.5% | 71.9% | +0.006 | -0.006 to +0.018 | $+297.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2777 | 37.6% | 32.8% | +0.048 | +0.032 to +0.064 | $+1335.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 540 | 62.8% | 51.5% | +0.113 | +0.073 to +0.152 | $+609.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1882 -> **model is sharper**

## 3:00 left (4932 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4855 | 66.3% | 63.5% | +0.028 | +0.017 to +0.040 | $+1378.76 | PASSES |
| Lean (bet the side BTC is on now) | 4862 | 75.6% | 75.2% | +0.004 | -0.008 to +0.016 | $+193.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3105 | 32.4% | 28.2% | +0.043 | +0.029 to +0.056 | $+1323.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 184 | 83.7% | 72.2% | +0.115 | +0.061 to +0.169 | $+211.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1691 -> **model is sharper**

## 2:00 left (4979 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4634 | 61.7% | 59.4% | +0.023 | +0.012 to +0.033 | $+1048.55 | PASSES |
| Lean (bet the side BTC is on now) | 4557 | 82.6% | 80.3% | +0.023 | +0.013 to +0.034 | $+1068.69 | PASSES |
| Edge (model beats the ask by 3c+) | 3717 | 21.1% | 19.4% | +0.017 | +0.006 to +0.027 | $+624.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 92.1% | 73.1% | +0.190 | +0.143 to +0.238 | $+241.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1270 -> **market is sharper**

## 1:00 left (4939 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3664 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1110.65 | PASSES |
| Lean (bet the side BTC is on now) | 3031 | 86.8% | 81.7% | +0.051 | +0.039 to +0.063 | $+1546.32 | PASSES |
| Edge (model beats the ask by 3c+) | 4348 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1286.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5179, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5178, bias $-2.89, sd $33.04 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5947 | 3033 | 55% | 57% |
| 60%-70% | 5469 | 3298 | 65% | 70% |
| 70%-80% | 4362 | 2936 | 75% | 83% |
| 80%-90% | 8555 | 3890 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5165 | 24164 | 0.1546 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5213 (5165 with decision logging, v16+)
- Markets with a signal: 1574
- Alerts attempted: 745 · delivered: 730 · delivery failed: 15
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 538 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 631 markets, would have won 429, +556.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 278 markets, would have won 223, +762.56 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 679/730 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5395 · valid comparisons: 4939
- Missing/untrusted: 103 sampling gaps (>6s hole or <20 samples), 315 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.91, typical gap $7.62, worst $359.05
- Coinbase would have named the wrong winner: 119/4939 (2.4%)
- Rounds settling within $10 of the target: 560, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1377, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2425, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 729 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 537
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 745
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 350/729 | 379 | 0 | +446.58 |
| 10s | 321/729 | 408 | 0 | +408.34 |
| 20s | 275/729 | 454 | 0 | +177.27 |
| 30s | 192/729 | 537 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 491 · loops: 810010 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
