# polybot report

Updated 2026-12-14 18:56 UTC | 25548 checkpoints logged | 24237 graded | 5191 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5143 settled rounds observed · 742 alerts (728 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4918 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 455
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1584 on 5143 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 350/728 · 10s 321/728 · 20s 275/728 · 30s 192/728
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 489 runs, stalls over 5s 49/806715 loops, longest BTC price gap 21.8s · checks with no market quote 1197/25276 (book fallback used 9463) · bad close samples 103 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 445/727 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 158, of which right 108/158. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4593 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4553 | 66.0% | 65.6% | +0.004 | -0.009 to +0.018 | $+198.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 4556 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+47.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2273 | 45.0% | 38.1% | +0.068 | +0.050 to +0.086 | $+1549.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 877 | 63.5% | 50.6% | +0.129 | +0.098 to +0.160 | $+1130.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2102 -> **model is sharper**

## 3:30 left (4857 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4805 | 66.3% | 64.4% | +0.019 | +0.006 to +0.031 | $+890.86 | PASSES |
| Lean (bet the side BTC is on now) | 4811 | 72.5% | 71.9% | +0.006 | -0.006 to +0.019 | $+308.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2767 | 37.7% | 32.9% | +0.048 | +0.033 to +0.064 | $+1335.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 539 | 62.9% | 51.5% | +0.114 | +0.074 to +0.153 | $+613.71 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1882 -> **model is sharper**

## 3:00 left (4911 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4834 | 66.3% | 63.5% | +0.029 | +0.017 to +0.040 | $+1380.33 | PASSES |
| Lean (bet the side BTC is on now) | 4841 | 75.7% | 75.2% | +0.005 | -0.007 to +0.016 | $+218.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3091 | 32.4% | 28.2% | +0.042 | +0.029 to +0.056 | $+1312.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 183 | 83.6% | 72.2% | +0.115 | +0.060 to +0.169 | $+209.61 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1690 -> **model is sharper**

## 2:00 left (4958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4615 | 61.7% | 59.4% | +0.022 | +0.012 to +0.033 | $+1036.37 | PASSES |
| Lean (bet the side BTC is on now) | 4538 | 82.6% | 80.3% | +0.024 | +0.013 to +0.034 | $+1081.95 | PASSES |
| Edge (model beats the ask by 3c+) | 3701 | 21.1% | 19.4% | +0.017 | +0.006 to +0.027 | $+626.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 92.1% | 73.1% | +0.190 | +0.143 to +0.238 | $+241.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1270 -> **market is sharper**

## 1:00 left (4918 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3651 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1098.69 | PASSES |
| Lean (bet the side BTC is on now) | 3019 | 86.9% | 81.7% | +0.052 | +0.041 to +0.064 | $+1583.90 | PASSES |
| Edge (model beats the ask by 3c+) | 4328 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1253.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5157, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5156, bias $-2.94, sd $33.09 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5929 | 3024 | 55% | 57% |
| 60%-70% | 5447 | 3282 | 65% | 70% |
| 70%-80% | 4335 | 2920 | 75% | 83% |
| 80%-90% | 8515 | 3873 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5143 | 24057 | 0.1544 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5191 (5143 with decision logging, v16+)
- Markets with a signal: 1571
- Alerts attempted: 742 · delivered: 728 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 536 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 630 markets, would have won 428, +553.91 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 278 markets, would have won 223, +762.56 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 677/728 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5373 · valid comparisons: 4918
- Missing/untrusted: 103 sampling gaps (>6s hole or <20 samples), 314 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.94, typical gap $7.63, worst $359.05
- Coinbase would have named the wrong winner: 119/4918 (2.4%)
- Rounds settling within $10 of the target: 555, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1367, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2412, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 727 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 535
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 742
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 350/727 | 377 | 0 | +446.58 |
| 10s | 321/727 | 406 | 0 | +408.34 |
| 20s | 275/727 | 452 | 0 | +177.27 |
| 30s | 192/727 | 535 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 489 · loops: 806715 · loops over 5s: 49 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
