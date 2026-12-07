# polybot report

Updated 2026-12-07 03:51 UTC | 15633 checkpoints logged | 15043 graded | 3182 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3134 settled rounds observed · 481 alerts (474 delivered) · **123 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 85/2998 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 252
2. **Model vs market accuracy (Brier, lower is better):** model 0.1549 vs market 0.1585 on 3134 rounds -> model sharper
3. **Simulated profit after fees:** -174.30 on 123 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.45 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 123 trades at the live 0.11 coefficient -184.81 · zero fee -107.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 214/474 · 10s 201/474 · 20s 171/474 · 30s 123/474
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 296 runs, stalls over 5s 23/488327 loops, longest BTC price gap 21.8s · checks with no market quote 476/15361 (book fallback used 5965) · bad close samples 63 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 123/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 123/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 283/472 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 123 tickets at every delay (right 51/123): 5s -190.29 · 10s -195.49 · 20s -180.24 · 30s -174.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 91, of which right 62/91. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2874 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2837 | 66.8% | 65.4% | +0.015 | -0.002 to +0.032 | $+417.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 2840 | 68.1% | 67.6% | +0.006 | -0.011 to +0.022 | $+161.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1473 | 45.6% | 38.9% | +0.066 | +0.044 to +0.089 | $+978.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 612 | 62.7% | 50.7% | +0.121 | +0.083 to +0.159 | $+738.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2102 -> **model is sharper**

## 3:30 left (3036 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2988 | 66.0% | 64.3% | +0.017 | +0.001 to +0.032 | $+500.52 | PASSES |
| Lean (bet the side BTC is on now) | 2994 | 72.7% | 71.7% | +0.010 | -0.006 to +0.025 | $+293.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1748 | 37.9% | 33.4% | +0.045 | +0.025 to +0.065 | $+782.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 335 | 61.8% | 51.3% | +0.105 | +0.055 to +0.156 | $+352.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1873 -> **model is sharper**

## 3:00 left (3061 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3000 | 67.3% | 64.0% | +0.033 | +0.018 to +0.047 | $+988.68 | PASSES |
| Lean (bet the side BTC is on now) | 3004 | 76.0% | 75.3% | +0.006 | -0.008 to +0.021 | $+188.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1944 | 31.8% | 28.5% | +0.034 | +0.016 to +0.051 | $+651.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 87.4% | 72.1% | +0.153 | +0.094 to +0.212 | $+194.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1664 -> **model is sharper**

## 2:00 left (3058 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2819 | 60.7% | 59.3% | +0.014 | +0.001 to +0.028 | $+400.32 | PASSES |
| Lean (bet the side BTC is on now) | 2764 | 82.0% | 80.3% | +0.018 | +0.004 to +0.031 | $+487.75 | PASSES |
| Edge (model beats the ask by 3c+) | 2301 | 20.8% | 19.4% | +0.014 | +0.001 to +0.027 | $+320.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 80 | 88.8% | 72.6% | +0.161 | +0.091 to +0.231 | $+128.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1285 vs market 0.1280 -> **market is sharper**

## 1:00 left (3014 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2199 | 49.2% | 45.9% | +0.032 | +0.019 to +0.045 | $+709.16 | PASSES |
| Lean (bet the side BTC is on now) | 1802 | 86.3% | 81.3% | +0.050 | +0.034 to +0.066 | $+901.00 | PASSES |
| Edge (model beats the ask by 3c+) | 2654 | 14.7% | 11.7% | +0.030 | +0.020 to +0.040 | $+792.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3151, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3150, bias $-4.77, sd $38.57 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3667 | 1856 | 55% | 57% |
| 60%-70% | 3299 | 1993 | 65% | 71% |
| 70%-80% | 2716 | 1803 | 75% | 82% |
| 80%-90% | 5350 | 2378 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3134 | 14863 | 0.1549 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3182 (3134 with decision logging, v16+)
- Markets with a signal: 1046
- Alerts attempted: 481 · delivered: 474 · delivery failed: 7
- Simulated fills (quote available, size not verified): 123
- Expired alerts: 351 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 410 markets, would have won 276, +326.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 210 markets, would have won 166, +563.31 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 434/474 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3250 · valid comparisons: 2998
- Missing/untrusted: 63 sampling gaps (>6s hole or <20 samples), 157 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.25, typical gap $8.60, worst $359.05
- Coinbase would have named the wrong winner: 85/2998 (2.8%)
- Rounds settling within $10 of the target: 320, wrong winner 79 (25%)
- Rounds settling within $25 of the target: 801, wrong winner 85 (11%)
- Rounds settling within $50 of the target: 1397, wrong winner 85 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 472 (goal: 300)
- Simulated paper trades: 123 · no-trade (expired/unconfirmed): 349
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/123 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -174.30 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 481
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 214/472 | 258 | 0 | +154.52 |
| 10s | 201/472 | 271 | 0 | +117.73 |
| 20s | 171/472 | 301 | 0 | -17.88 |
| 30s | 123/472 | 349 | 0 | -174.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 296 · loops: 488327 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
