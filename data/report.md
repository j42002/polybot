# polybot report

Updated 2026-12-27 05:03 UTC | 41408 checkpoints logged | 37468 graded | 8415 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8367 settled rounds observed · 1125 alerts (1097 delivered) · **282 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/7988 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 824
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1576 on 8367 rounds -> model sharper
3. **Simulated profit after fees:** -290.09 on 282 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.42 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 282 trades at the live 0.11 coefficient -314.02 · zero fee -138.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 553/1097 · 10s 483/1097 · 20s 384/1097 · 30s 282/1097
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 802 runs, stalls over 5s 84/1323062 loops, longest BTC price gap 1162.7s · checks with no market quote 3828/41136 (book fallback used 14033) · bad close samples 179 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 282/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 282/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 673/1096 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 282 tickets at every delay (right 118/282): 5s -388.91 · 10s -395.29 · 20s -377.86 · 30s -290.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 271, of which right 184/271. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6803 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6756 | 66.0% | 65.3% | +0.006 | -0.005 to +0.017 | $+423.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 6766 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+201.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3338 | 45.1% | 38.6% | +0.065 | +0.049 to +0.080 | $+2158.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1324 | 63.8% | 50.7% | +0.131 | +0.106 to +0.156 | $+1733.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2101 -> **model is sharper**

## 3:30 left (7226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7163 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1218.50 | PASSES |
| Lean (bet the side BTC is on now) | 7178 | 72.6% | 71.7% | +0.008 | -0.002 to +0.018 | $+593.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4074 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+1997.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 813 | 62.6% | 50.9% | +0.118 | +0.085 to +0.150 | $+955.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1887 -> **model is sharper**

## 3:00 left (7410 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7317 | 66.1% | 63.4% | +0.026 | +0.017 to +0.035 | $+1910.38 | PASSES |
| Lean (bet the side BTC is on now) | 7333 | 75.7% | 75.0% | +0.007 | -0.002 to +0.017 | $+525.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4564 | 32.1% | 28.4% | +0.037 | +0.026 to +0.049 | $+1706.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 265 | 85.3% | 72.1% | +0.131 | +0.089 to +0.174 | $+348.18 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1687 -> **model is sharper**

## 2:00 left (8036 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7549 | 61.9% | 59.5% | +0.025 | +0.016 to +0.033 | $+1860.92 | PASSES |
| Lean (bet the side BTC is on now) | 7444 | 81.8% | 79.7% | +0.021 | +0.013 to +0.029 | $+1563.25 | PASSES |
| Edge (model beats the ask by 3c+) | 5975 | 22.3% | 20.1% | +0.022 | +0.014 to +0.030 | $+1315.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 235 | 89.8% | 72.3% | +0.175 | +0.136 to +0.214 | $+411.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1305 vs market 0.1309 -> **model is sharper**

## 1:00 left (7993 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6058 | 50.4% | 47.3% | +0.031 | +0.023 to +0.038 | $+1856.72 | PASSES |
| Lean (bet the side BTC is on now) | 5075 | 86.7% | 81.7% | +0.050 | +0.041 to +0.059 | $+2535.74 | PASSES |
| Edge (model beats the ask by 3c+) | 7031 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1888.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8381, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8379, bias $-1.43, sd $32.74 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9193 | 4705 | 55% | 57% |
| 60%-70% | 8331 | 5099 | 65% | 71% |
| 70%-80% | 6636 | 4551 | 75% | 83% |
| 80%-90% | 13297 | 6178 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8367 | 37288 | 0.1541 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8415 (8367 with decision logging, v16+)
- Markets with a signal: 2415
- Alerts attempted: 1125 · delivered: 1097 · delivery failed: 28
- Simulated fills (quote available, size not verified): 282
- Expired alerts: 815 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 967 markets, would have won 666, +917.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 426 markets, would have won 340, +1141.05 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1042/1097 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8812 · valid comparisons: 7988
- Missing/untrusted: 179 sampling gaps (>6s hole or <20 samples), 607 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.70, typical gap $15.15, worst $559.71
- Coinbase would have named the wrong winner: 167/7988 (2.1%)
- Rounds settling within $10 of the target: 995, wrong winner 156 (16%)
- Rounds settling within $25 of the target: 2421, wrong winner 163 (7%)
- Rounds settling within $50 of the target: 4194, wrong winner 163 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1096 (goal: 300)
- Simulated paper trades: 282 · no-trade (expired/unconfirmed): 814
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/282 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -290.09 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1125
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 553/1096 | 543 | 0 | +636.03 |
| 10s | 483/1096 | 613 | 0 | +446.80 |
| 20s | 384/1096 | 712 | 0 | +16.17 |
| 30s | 282/1096 | 814 | 0 | -290.09 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 802 · loops: 1323062 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
