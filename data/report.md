# polybot report

Updated 2026-12-07 19:02 UTC | 16467 checkpoints logged | 15867 graded | 3354 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3306 settled rounds observed · 505 alerts (498 delivered) · **129 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3159 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 267
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1582 on 3306 rounds -> model sharper
3. **Simulated profit after fees:** -166.82 on 129 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.28 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 129 trades at the live 0.11 coefficient -177.86 · zero fee -97.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 226/498 · 10s 213/498 · 20s 179/498 · 30s 129/498
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 312 runs, stalls over 5s 24/514726 loops, longest BTC price gap 21.8s · checks with no market quote 486/16195 (book fallback used 6192) · bad close samples 67 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 129/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 129/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 299/497 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 129 tickets at every delay (right 54/129): 5s -185.98 · 10s -191.18 · 20s -175.88 · 30s -166.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 97, of which right 68/97. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3036 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2999 | 66.7% | 65.4% | +0.013 | -0.003 to +0.030 | $+394.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 3002 | 67.8% | 67.6% | +0.002 | -0.015 to +0.018 | $+53.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1558 | 45.3% | 38.5% | +0.068 | +0.046 to +0.090 | $+1055.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 637 | 63.1% | 50.6% | +0.125 | +0.088 to +0.162 | $+796.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2106 -> **model is sharper**

## 3:30 left (3204 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3156 | 66.3% | 64.5% | +0.018 | +0.003 to +0.033 | $+569.37 | PASSES |
| Lean (bet the side BTC is on now) | 3162 | 72.7% | 71.8% | +0.009 | -0.006 to +0.024 | $+289.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1854 | 37.6% | 33.1% | +0.045 | +0.026 to +0.064 | $+832.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 356 | 62.4% | 51.3% | +0.110 | +0.061 to +0.159 | $+392.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1867 -> **model is sharper**

## 3:00 left (3228 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3164 | 67.2% | 64.0% | +0.032 | +0.018 to +0.046 | $+1007.97 | PASSES |
| Lean (bet the side BTC is on now) | 3168 | 75.8% | 75.4% | +0.004 | -0.010 to +0.018 | $+118.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2056 | 31.6% | 28.2% | +0.034 | +0.017 to +0.051 | $+697.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 131 | 87.0% | 72.1% | +0.149 | +0.090 to +0.207 | $+194.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1663 -> **model is sharper**

## 2:00 left (3223 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2970 | 60.7% | 59.3% | +0.014 | +0.002 to +0.027 | $+429.07 | PASSES |
| Lean (bet the side BTC is on now) | 2909 | 82.0% | 80.3% | +0.017 | +0.004 to +0.030 | $+497.06 | PASSES |
| Edge (model beats the ask by 3c+) | 2434 | 20.7% | 19.3% | +0.014 | +0.001 to +0.027 | $+346.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 82 | 89.0% | 72.7% | +0.164 | +0.095 to +0.232 | $+134.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1277 -> **market is sharper**

## 1:00 left (3176 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2324 | 49.1% | 46.0% | +0.032 | +0.019 to +0.044 | $+740.08 | PASSES |
| Lean (bet the side BTC is on now) | 1901 | 86.4% | 81.5% | +0.050 | +0.035 to +0.065 | $+945.38 | PASSES |
| Edge (model beats the ask by 3c+) | 2801 | 14.7% | 11.7% | +0.030 | +0.021 to +0.040 | $+842.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0821 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3323, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3322, bias $-4.59, sd $38.21 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3877 | 1963 | 55% | 57% |
| 60%-70% | 3471 | 2102 | 65% | 71% |
| 70%-80% | 2858 | 1901 | 75% | 82% |
| 80%-90% | 5650 | 2506 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3306 | 15687 | 0.1546 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3354 (3306 with decision logging, v16+)
- Markets with a signal: 1094
- Alerts attempted: 505 · delivered: 498 · delivery failed: 7
- Simulated fills (quote available, size not verified): 129
- Expired alerts: 369 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 431 markets, would have won 292, +374.59 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 214 markets, would have won 170, +578.72 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 458/498 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3426 · valid comparisons: 3159
- Missing/untrusted: 67 sampling gaps (>6s hole or <20 samples), 168 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.13, typical gap $8.47, worst $359.05
- Coinbase would have named the wrong winner: 89/3159 (2.8%)
- Rounds settling within $10 of the target: 330, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 825, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1453, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 497 (goal: 300)
- Simulated paper trades: 129 · no-trade (expired/unconfirmed): 368
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/129 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -166.82 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 505
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 226/497 | 271 | 0 | +237.30 |
| 10s | 213/497 | 284 | 0 | +200.51 |
| 20s | 179/497 | 318 | 0 | +12.98 |
| 30s | 129/497 | 368 | 0 | -166.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 312 · loops: 514726 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
