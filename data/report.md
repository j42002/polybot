# polybot report

Updated 2026-12-06 05:05 UTC | 14380 checkpoints logged | 13830 graded | 2926 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2878 settled rounds observed · 450 alerts (443 delivered) · **121 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 83/2779 valid rounds (3.0%) where Coinbase points at the wrong winner · missing 208
2. **Model vs market accuracy (Brier, lower is better):** model 0.1554 vs market 0.1584 on 2878 rounds -> model sharper
3. **Simulated profit after fees:** -184.24 on 121 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.55 to +0.51
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 121 trades at the live 0.11 coefficient -194.54 · zero fee -119.08. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 207/443 · 10s 195/443 · 20s 166/443 · 30s 121/443
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 272 runs, stalls over 5s 23/448727 loops, longest BTC price gap 21.8s · checks with no market quote 436/14108 (book fallback used 5625) · bad close samples 58 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 121/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 121/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 263/441 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 121 tickets at every delay (right 50/121): 5s -195.42 · 10s -200.62 · 20s -190.24 · 30s -184.24. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 86, of which right 59/86. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2639 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2627 | 66.9% | 65.3% | +0.016 | -0.001 to +0.034 | $+422.05 | NO EDGE |
| Lean (bet the side BTC is on now) | 2630 | 68.0% | 67.5% | +0.005 | -0.012 to +0.023 | $+136.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1359 | 45.8% | 39.1% | +0.066 | +0.043 to +0.090 | $+902.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 574 | 62.5% | 50.8% | +0.118 | +0.079 to +0.157 | $+675.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2104 -> **model is sharper**

## 3:30 left (2794 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2773 | 65.8% | 64.3% | +0.015 | -0.001 to +0.031 | $+409.66 | NO EDGE |
| Lean (bet the side BTC is on now) | 2779 | 72.6% | 71.6% | +0.010 | -0.006 to +0.026 | $+267.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1622 | 37.9% | 33.5% | +0.044 | +0.024 to +0.065 | $+716.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 317 | 60.9% | 51.2% | +0.097 | +0.045 to +0.149 | $+307.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1881 -> **model is sharper**

## 3:00 left (2816 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2783 | 67.4% | 63.9% | +0.035 | +0.020 to +0.050 | $+978.33 | PASSES |
| Lean (bet the side BTC is on now) | 2786 | 76.0% | 75.2% | +0.007 | -0.008 to +0.022 | $+204.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1798 | 32.2% | 28.8% | +0.034 | +0.016 to +0.052 | $+612.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 87.0% | 72.1% | +0.149 | +0.088 to +0.209 | $+183.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1669 -> **model is sharper**

## 2:00 left (2810 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2611 | 60.9% | 59.4% | +0.015 | +0.001 to +0.029 | $+383.90 | PASSES |
| Lean (bet the side BTC is on now) | 2563 | 81.9% | 80.2% | +0.016 | +0.002 to +0.030 | $+418.12 | PASSES |
| Edge (model beats the ask by 3c+) | 2126 | 20.6% | 19.6% | +0.010 | -0.003 to +0.024 | $+221.00 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 77 | 88.3% | 72.4% | +0.159 | +0.086 to +0.232 | $+122.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1275 -> **market is sharper**

## 1:00 left (2771 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2035 | 49.4% | 46.2% | +0.032 | +0.018 to +0.045 | $+644.32 | PASSES |
| Lean (bet the side BTC is on now) | 1679 | 86.2% | 81.6% | +0.047 | +0.031 to +0.063 | $+785.46 | PASSES |
| Edge (model beats the ask by 3c+) | 2463 | 14.5% | 11.8% | +0.027 | +0.017 to +0.037 | $+674.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0836 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2921, bias $-0.01, sd $0.30 (set BASIS_SD near 0)
- spot at open: n=2920, bias $-4.99, sd $39.20 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3361 | 1711 | 55% | 57% |
| 60%-70% | 3047 | 1842 | 65% | 71% |
| 70%-80% | 2500 | 1660 | 75% | 81% |
| 80%-90% | 4911 | 2181 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2878 | 13650 | 0.1554 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2926 (2878 with decision logging, v16+)
- Markets with a signal: 986
- Alerts attempted: 450 · delivered: 443 · delivery failed: 7
- Simulated fills (quote available, size not verified): 121
- Expired alerts: 322 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 391 markets, would have won 262, +299.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 198 markets, would have won 155, +512.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 405/443 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2987 · valid comparisons: 2779
- Missing/untrusted: 58 sampling gaps (>6s hole or <20 samples), 142 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.46, typical gap $8.86, worst $359.05
- Coinbase would have named the wrong winner: 83/2779 (3.0%)
- Rounds settling within $10 of the target: 303, wrong winner 77 (25%)
- Rounds settling within $25 of the target: 755, wrong winner 83 (11%)
- Rounds settling within $50 of the target: 1322, wrong winner 83 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 441 (goal: 300)
- Simulated paper trades: 121 · no-trade (expired/unconfirmed): 320
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 50/121 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -184.24 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 450
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 207/441 | 234 | 0 | +141.37 |
| 10s | 195/441 | 246 | 0 | +109.63 |
| 20s | 166/441 | 275 | 0 | -20.08 |
| 30s | 121/441 | 320 | 0 | -184.24 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 272 · loops: 448727 · loops over 5s: 23 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
