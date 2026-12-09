# polybot report

Updated 2026-12-09 14:40 UTC | 18871 checkpoints logged | 18173 graded | 3845 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3797 settled rounds observed · 566 alerts (558 delivered) · **147 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 92/3628 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 304
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1581 on 3797 rounds -> model sharper
3. **Simulated profit after fees:** -153.97 on 147 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 147 trades at the live 0.11 coefficient -166.61 · zero fee -74.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 256/558 · 10s 238/558 · 20s 201/558 · 30s 147/558
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 358 runs, stalls over 5s 33/590608 loops, longest BTC price gap 21.8s · checks with no market quote 585/18599 (book fallback used 7136) · bad close samples 75 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 147/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 147/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 341/557 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 147 tickets at every delay (right 62/147): 5s -190.00 · 10s -197.63 · 20s -183.57 · 30s -153.97. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 109, of which right 77/109. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3467 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3430 | 66.5% | 65.6% | +0.009 | -0.006 to +0.025 | $+320.85 | NO EDGE |
| Lean (bet the side BTC is on now) | 3433 | 67.9% | 67.7% | +0.002 | -0.014 to +0.017 | $+58.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1748 | 45.0% | 38.1% | +0.069 | +0.048 to +0.090 | $+1205.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 692 | 63.3% | 50.6% | +0.127 | +0.092 to +0.163 | $+880.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2115 -> **model is sharper**

## 3:30 left (3674 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3626 | 66.6% | 64.5% | +0.021 | +0.007 to +0.035 | $+756.13 | PASSES |
| Lean (bet the side BTC is on now) | 3632 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+405.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2118 | 37.5% | 32.8% | +0.047 | +0.029 to +0.065 | $+995.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 409 | 62.8% | 51.4% | +0.114 | +0.069 to +0.160 | $+467.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1865 -> **model is sharper**

## 3:00 left (3698 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3632 | 67.0% | 64.0% | +0.030 | +0.017 to +0.044 | $+1101.86 | PASSES |
| Lean (bet the side BTC is on now) | 3636 | 76.0% | 75.4% | +0.005 | -0.008 to +0.019 | $+193.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2352 | 31.6% | 28.0% | +0.036 | +0.021 to +0.052 | $+851.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 145 | 87.6% | 72.2% | +0.154 | +0.099 to +0.209 | $+222.89 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1668 -> **model is sharper**

## 2:00 left (3694 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3409 | 61.0% | 58.9% | +0.020 | +0.008 to +0.032 | $+697.73 | PASSES |
| Lean (bet the side BTC is on now) | 3341 | 82.3% | 80.3% | +0.020 | +0.008 to +0.032 | $+665.74 | PASSES |
| Edge (model beats the ask by 3c+) | 2785 | 20.7% | 19.2% | +0.015 | +0.003 to +0.027 | $+420.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 93 | 90.3% | 73.1% | +0.173 | +0.112 to +0.233 | $+160.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1265 -> **market is sharper**

## 1:00 left (3640 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2677 | 49.5% | 46.0% | +0.035 | +0.023 to +0.046 | $+935.47 | PASSES |
| Lean (bet the side BTC is on now) | 2189 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1128.66 | PASSES |
| Edge (model beats the ask by 3c+) | 3209 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+963.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3814, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3813, bias $-4.19, sd $36.48 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4464 | 2253 | 55% | 57% |
| 60%-70% | 4007 | 2424 | 65% | 71% |
| 70%-80% | 3244 | 2174 | 75% | 82% |
| 80%-90% | 6447 | 2873 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3797 | 17993 | 0.1542 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3845 (3797 with decision logging, v16+)
- Markets with a signal: 1216
- Alerts attempted: 566 · delivered: 558 · delivery failed: 8
- Simulated fills (quote available, size not verified): 147
- Expired alerts: 411 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 486 markets, would have won 331, +434.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 228 markets, would have won 182, +623.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 517/558 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3932 · valid comparisons: 3628
- Missing/untrusted: 75 sampling gaps (>6s hole or <20 samples), 197 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.48, typical gap $8.16, worst $359.05
- Coinbase would have named the wrong winner: 92/3628 (2.5%)
- Rounds settling within $10 of the target: 372, wrong winner 86 (23%)
- Rounds settling within $25 of the target: 934, wrong winner 92 (10%)
- Rounds settling within $50 of the target: 1662, wrong winner 92 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 557 (goal: 300)
- Simulated paper trades: 147 · no-trade (expired/unconfirmed): 410
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/147 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -153.97 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 566
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1592 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 256/557 | 301 | 0 | +282.11 |
| 10s | 238/557 | 319 | 0 | +228.17 |
| 20s | 201/557 | 356 | 0 | +45.33 |
| 30s | 147/557 | 410 | 0 | -153.97 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 358 · loops: 590608 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
