# polybot report

Updated 2026-12-16 22:11 UTC | 28269 checkpoints logged | 26955 graded | 5752 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5704 settled rounds observed · 791 alerts (775 delivered) · **204 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5447 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 519
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1586 on 5704 rounds -> model sharper
3. **Simulated profit after fees:** -104.74 on 204 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.15 to +1.12
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 204 trades at the live 0.11 coefficient -122.29 · zero fee +6.39. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 383/775 · 10s 350/775 · 20s 297/775 · 30s 204/775
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 543 runs, stalls over 5s 53/895801 loops, longest BTC price gap 21.8s · checks with no market quote 1200/27997 (book fallback used 10667) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 204/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 204/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 477/774 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 204 tickets at every delay (right 91/204): 5s -174.25 · 10s -180.42 · 20s -174.01 · 30s -104.74. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 179, of which right 125/179. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5142 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5102 | 66.0% | 65.7% | +0.003 | -0.010 to +0.016 | $+154.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 5105 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-22.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2518 | 44.3% | 37.8% | +0.065 | +0.048 to +0.083 | $+1645.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 954 | 64.0% | 50.6% | +0.134 | +0.105 to +0.164 | $+1282.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (5408 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5355 | 66.0% | 64.5% | +0.014 | +0.003 to +0.026 | $+755.53 | PASSES |
| Lean (bet the side BTC is on now) | 5361 | 72.6% | 72.0% | +0.006 | -0.006 to +0.018 | $+317.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3064 | 36.9% | 32.4% | +0.045 | +0.030 to +0.060 | $+1386.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 576 | 63.0% | 51.2% | +0.118 | +0.080 to +0.157 | $+681.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1882 -> **model is sharper**

## 3:00 left (5461 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5381 | 66.1% | 63.5% | +0.026 | +0.015 to +0.037 | $+1400.87 | PASSES |
| Lean (bet the side BTC is on now) | 5388 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+279.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3430 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1371.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 196 | 84.2% | 72.1% | +0.120 | +0.069 to +0.172 | $+236.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1688 -> **model is sharper**

## 2:00 left (5497 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5127 | 61.9% | 59.7% | +0.021 | +0.011 to +0.031 | $+1086.64 | PASSES |
| Lean (bet the side BTC is on now) | 5044 | 82.6% | 80.3% | +0.022 | +0.013 to +0.032 | $+1133.58 | PASSES |
| Edge (model beats the ask by 3c+) | 4106 | 21.2% | 19.3% | +0.019 | +0.009 to +0.029 | $+762.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 144 | 92.4% | 73.0% | +0.193 | +0.149 to +0.237 | $+278.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1277 -> **model is sharper**

## 1:00 left (5447 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4050 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1129.00 | PASSES |
| Lean (bet the side BTC is on now) | 3358 | 86.8% | 81.9% | +0.049 | +0.038 to +0.061 | $+1655.97 | PASSES |
| Edge (model beats the ask by 3c+) | 4801 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1453.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5718, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5717, bias $-2.81, sd $32.40 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6601 | 3365 | 55% | 57% |
| 60%-70% | 6097 | 3661 | 65% | 70% |
| 70%-80% | 4834 | 3262 | 75% | 83% |
| 80%-90% | 9412 | 4291 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5704 | 26775 | 0.1548 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5752 (5704 with decision logging, v16+)
- Markets with a signal: 1707
- Alerts attempted: 791 · delivered: 775 · delivery failed: 16
- Simulated fills (quote available, size not verified): 204
- Expired alerts: 571 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 704 markets, would have won 483, +686.52 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 295 markets, would have won 238, +817.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 724/775 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5966 · valid comparisons: 5447
- Missing/untrusted: 114 sampling gaps (>6s hole or <20 samples), 367 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.79, typical gap $7.33, worst $359.05
- Coinbase would have named the wrong winner: 124/5447 (2.3%)
- Rounds settling within $10 of the target: 612, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1499, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2651, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 774 (goal: 300)
- Simulated paper trades: 204 · no-trade (expired/unconfirmed): 570
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 91/204 = 45% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -104.74 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 791
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 383/774 | 391 | 0 | +609.95 |
| 10s | 350/774 | 424 | 0 | +553.60 |
| 20s | 297/774 | 477 | 0 | +267.70 |
| 30s | 204/774 | 570 | 0 | -104.74 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 543 · loops: 895801 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
