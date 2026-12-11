# polybot report

Updated 2026-12-11 03:40 UTC | 20796 checkpoints logged | 19912 graded | 4229 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4181 settled rounds observed · 633 alerts (625 delivered) · **159 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3996 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 365
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 4181 rounds -> model sharper
3. **Simulated profit after fees:** -179.62 on 159 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.95 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 159 trades at the live 0.11 coefficient -193.29 · zero fee -93.23. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 278/625 · 10s 257/625 · 20s 220/625 · 30s 159/625
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 397 runs, stalls over 5s 35/654954 loops, longest BTC price gap 21.8s · checks with no market quote 770/20524 (book fallback used 7751) · bad close samples 84 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 159/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 159/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 382/623 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 159 tickets at every delay (right 67/159): 5s -218.67 · 10s -226.46 · 20s -213.79 · 30s -179.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 119, of which right 83/119. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3794 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3756 | 66.2% | 65.4% | +0.008 | -0.007 to +0.022 | $+290.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 3759 | 68.1% | 67.7% | +0.004 | -0.011 to +0.019 | $+154.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1913 | 45.1% | 38.1% | +0.069 | +0.049 to +0.089 | $+1326.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 759 | 63.5% | 50.6% | +0.129 | +0.096 to +0.163 | $+981.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2109 -> **model is sharper**

## 3:30 left (4015 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3965 | 66.5% | 64.3% | +0.022 | +0.008 to +0.035 | $+865.50 | PASSES |
| Lean (bet the side BTC is on now) | 3971 | 73.0% | 71.7% | +0.012 | -0.001 to +0.025 | $+478.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2307 | 37.9% | 32.9% | +0.050 | +0.033 to +0.067 | $+1156.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 449 | 63.3% | 51.4% | +0.118 | +0.075 to +0.162 | $+531.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1825 vs market 0.1869 -> **model is sharper**

## 3:00 left (4042 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3973 | 67.1% | 63.6% | +0.035 | +0.022 to +0.047 | $+1371.94 | PASSES |
| Lean (bet the side BTC is on now) | 3977 | 76.3% | 75.4% | +0.009 | -0.004 to +0.022 | $+358.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2562 | 32.0% | 28.1% | +0.038 | +0.023 to +0.053 | $+983.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 155 | 87.7% | 72.3% | +0.155 | +0.102 to +0.207 | $+239.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1636 vs market 0.1664 -> **model is sharper**

## 2:00 left (4056 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3749 | 61.6% | 59.4% | +0.022 | +0.011 to +0.034 | $+829.24 | PASSES |
| Lean (bet the side BTC is on now) | 3680 | 82.5% | 80.3% | +0.022 | +0.011 to +0.034 | $+818.51 | PASSES |
| Edge (model beats the ask by 3c+) | 3053 | 20.4% | 19.1% | +0.013 | +0.002 to +0.025 | $+405.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 89.9% | 73.0% | +0.169 | +0.109 to +0.229 | $+167.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1265 vs market 0.1255 -> **market is sharper**

## 1:00 left (4005 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2942 | 49.1% | 45.7% | +0.034 | +0.023 to +0.045 | $+992.55 | PASSES |
| Lean (bet the side BTC is on now) | 2406 | 86.7% | 81.3% | +0.055 | +0.042 to +0.068 | $+1319.86 | PASSES |
| Edge (model beats the ask by 3c+) | 3530 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1020.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0801 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4198, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4197, bias $-3.96, sd $35.73 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4891 | 2482 | 55% | 57% |
| 60%-70% | 4408 | 2670 | 65% | 71% |
| 70%-80% | 3566 | 2393 | 75% | 83% |
| 80%-90% | 7036 | 3154 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4181 | 19732 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4229 (4181 with decision logging, v16+)
- Markets with a signal: 1331
- Alerts attempted: 633 · delivered: 625 · delivery failed: 8
- Simulated fills (quote available, size not verified): 159
- Expired alerts: 466 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 523 markets, would have won 358, +490.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 243 markets, would have won 194, +666.49 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 578/625 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4361 · valid comparisons: 3996
- Missing/untrusted: 84 sampling gaps (>6s hole or <20 samples), 245 not settled yet, 36 without a published settlement price
- Coinbase minus settlement: bias $-2.98, typical gap $8.00, worst $359.05
- Coinbase would have named the wrong winner: 96/3996 (2.4%)
- Rounds settling within $10 of the target: 412, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1014, wrong winner 96 (9%)
- Rounds settling within $50 of the target: 1810, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 623 (goal: 300)
- Simulated paper trades: 159 · no-trade (expired/unconfirmed): 464
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 67/159 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -179.62 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 633
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 278/623 | 345 | 0 | +267.53 |
| 10s | 257/623 | 366 | 0 | +216.31 |
| 20s | 220/623 | 403 | 0 | +32.08 |
| 30s | 159/623 | 464 | 0 | -179.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 397 · loops: 654954 · loops over 5s: 35 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
