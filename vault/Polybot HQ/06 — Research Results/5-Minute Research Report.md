---
polybot_auto: true
updated: 2026-12-04 04:47 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 04:46 UTC | 11819 checkpoints logged | 11401 graded | 2409 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2361 settled rounds observed · 361 alerts (355 delivered) · **108 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2285 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 142
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1594 on 2361 rounds -> model sharper
3. **Simulated profit after fees:** -147.02 on 108 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.82
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 108 trades at the live 0.11 coefficient -156.26 · zero fee -88.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 180/355 · 10s 170/355 · 20s 149/355 · 30s 108/355
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 221 runs, stalls over 5s 20/364586 loops, longest BTC price gap 21.8s · checks with no market quote 319/11547 (book fallback used 4710) · bad close samples 48 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 108/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 108/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 211/355 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 108 tickets at every delay (right 45/108): 5s -172.34 · 10s -174.43 · 20s -159.85 · 30s -147.02. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 72, of which right 47/72. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2182 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2170 | 66.5% | 65.7% | +0.007 | -0.012 to +0.026 | $+154.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 2173 | 67.5% | 68.0% | -0.005 | -0.024 to +0.014 | $-109.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1140 | 45.2% | 39.2% | +0.059 | +0.033 to +0.085 | $+676.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 478 | 62.3% | 51.2% | +0.111 | +0.068 to +0.154 | $+531.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2101 -> **model is sharper**

## 3:30 left (2303 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2282 | 65.7% | 64.6% | +0.011 | -0.006 to +0.029 | $+257.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 2288 | 72.4% | 72.0% | +0.004 | -0.014 to +0.021 | $+81.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1345 | 37.4% | 33.3% | +0.041 | +0.018 to +0.064 | $+553.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 252 | 58.7% | 50.9% | +0.078 | +0.018 to +0.138 | $+196.22 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1881 -> **model is sharper**

## 3:00 left (2318 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2286 | 67.2% | 64.1% | +0.032 | +0.015 to +0.048 | $+721.22 | PASSES |
| Lean (bet the side BTC is on now) | 2289 | 75.7% | 75.5% | +0.002 | -0.015 to +0.019 | $+49.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1489 | 31.8% | 28.8% | +0.030 | +0.010 to +0.050 | $+453.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 106 | 85.8% | 72.1% | +0.137 | +0.069 to +0.205 | $+145.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1665 -> **model is sharper**

## 2:00 left (2317 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2143 | 60.8% | 59.4% | +0.014 | -0.002 to +0.029 | $+296.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 2099 | 81.2% | 80.5% | +0.007 | -0.009 to +0.023 | $+151.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1750 | 20.9% | 19.4% | +0.015 | -0.001 to +0.030 | $+260.99 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 61 | 86.9% | 72.3% | +0.146 | +0.059 to +0.233 | $+88.94 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1310 vs market 0.1304 -> **market is sharper**

## 1:00 left (2281 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1666 | 48.8% | 45.9% | +0.029 | +0.014 to +0.044 | $+478.94 | PASSES |
| Lean (bet the side BTC is on now) | 1369 | 85.3% | 81.3% | +0.040 | +0.022 to +0.058 | $+549.49 | PASSES |
| Edge (model beats the ask by 3c+) | 2033 | 14.2% | 11.5% | +0.027 | +0.015 to +0.038 | $+541.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0868 vs market 0.0911 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2404, bias $-0.01, sd $0.33 (set BASIS_SD near 0)
- spot at open: n=2403, bias $-4.76, sd $30.31 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2698 | 1371 | 55% | 56% |
| 60%-70% | 2485 | 1500 | 65% | 70% |
| 70%-80% | 2068 | 1371 | 75% | 81% |
| 80%-90% | 4139 | 1804 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2361 | 11221 | 0.1569 | 0.1594 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2409 (2361 with decision logging, v16+)
- Markets with a signal: 806
- Alerts attempted: 361 · delivered: 355 · delivery failed: 6
- Simulated fills (quote available, size not verified): 108
- Expired alerts: 247 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 320 markets, would have won 208, +175.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 168 markets, would have won 130, +415.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 322/355 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2427 · valid comparisons: 2285
- Missing/untrusted: 48 sampling gaps (>6s hole or <20 samples), 86 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.58, typical gap $5.85, worst $109.38
- Coinbase would have named the wrong winner: 77/2285 (3.4%)
- Rounds settling within $10 of the target: 284, wrong winner 72 (25%)
- Rounds settling within $25 of the target: 702, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1206, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 355 (goal: 300)
- Simulated paper trades: 108 · no-trade (expired/unconfirmed): 247
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 45/108 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -147.02 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 361
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1574 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 180/355 | 175 | 0 | +52.23 |
| 10s | 170/355 | 185 | 0 | +27.56 |
| 20s | 149/355 | 206 | 0 | -17.00 |
| 30s | 108/355 | 247 | 0 | -147.02 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 221 · loops: 364586 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
