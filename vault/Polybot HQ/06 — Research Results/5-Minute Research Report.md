---
polybot_auto: true
updated: 2026-12-04 22:43 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 21:49 UTC | 12707 checkpoints logged | 12251 graded | 2592 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2544 settled rounds observed · 388 alerts (382 delivered) · **114 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2460 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 165
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1592 on 2544 rounds -> model sharper
3. **Simulated profit after fees:** -144.21 on 114 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.38 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 114 trades at the live 0.11 coefficient -153.96 · zero fee -82.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 192/382 · 10s 182/382 · 20s 158/382 · 30s 114/382
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 239 runs, stalls over 5s 20/394286 loops, longest BTC price gap 21.8s · checks with no market quote 361/12435 (book fallback used 5056) · bad close samples 51 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 114/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 114/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 225/382 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 114 tickets at every delay (right 48/114): 5s -158.95 · 10s -161.04 · 20s -150.66 · 30s -144.21. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 78, of which right 53/78. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2336 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2324 | 66.7% | 65.6% | +0.011 | -0.008 to +0.029 | $+245.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 2327 | 67.7% | 67.9% | -0.002 | -0.021 to +0.017 | $-48.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1213 | 45.3% | 39.1% | +0.062 | +0.037 to +0.087 | $+755.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 506 | 61.9% | 51.1% | +0.108 | +0.066 to +0.150 | $+546.13 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2107 -> **model is sharper**

## 3:30 left (2474 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2453 | 65.5% | 64.4% | +0.011 | -0.006 to +0.028 | $+273.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 2459 | 72.5% | 71.9% | +0.006 | -0.011 to +0.023 | $+155.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1446 | 37.6% | 33.2% | +0.044 | +0.022 to +0.066 | $+636.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 271 | 59.4% | 50.8% | +0.086 | +0.028 to +0.143 | $+232.19 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1890 -> **model is sharper**

## 3:00 left (2493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2461 | 67.5% | 64.0% | +0.034 | +0.018 to +0.050 | $+848.09 | PASSES |
| Lean (bet the side BTC is on now) | 2464 | 76.0% | 75.4% | +0.006 | -0.010 to +0.022 | $+143.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1601 | 32.1% | 28.7% | +0.034 | +0.014 to +0.053 | $+540.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 112 | 86.6% | 71.9% | +0.148 | +0.083 to +0.212 | $+165.28 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1671 -> **model is sharper**

## 2:00 left (2493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2309 | 60.9% | 59.6% | +0.014 | -0.001 to +0.028 | $+314.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 2264 | 81.6% | 80.5% | +0.011 | -0.004 to +0.026 | $+252.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1885 | 20.8% | 19.5% | +0.013 | -0.002 to +0.028 | $+241.70 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 67 | 88.1% | 72.6% | +0.154 | +0.075 to +0.234 | $+103.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1286 -> **market is sharper**

## 1:00 left (2455 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1802 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+544.92 | PASSES |
| Lean (bet the side BTC is on now) | 1479 | 85.8% | 81.5% | +0.043 | +0.026 to +0.060 | $+637.10 | PASSES |
| Edge (model beats the ask by 3c+) | 2186 | 14.3% | 11.5% | +0.027 | +0.017 to +0.038 | $+597.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0852 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2587, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2586, bias $-4.77, sd $31.65 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2907 | 1487 | 55% | 57% |
| 60%-70% | 2689 | 1619 | 65% | 70% |
| 70%-80% | 2225 | 1480 | 75% | 81% |
| 80%-90% | 4419 | 1948 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2544 | 12071 | 0.1562 | 0.1592 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2592 (2544 with decision logging, v16+)
- Markets with a signal: 862
- Alerts attempted: 388 · delivered: 382 · delivery failed: 6
- Simulated fills (quote available, size not verified): 114
- Expired alerts: 268 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 343 markets, would have won 226, +217.48 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 176 markets, would have won 137, +446.68 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 347/382 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2625 · valid comparisons: 2460
- Missing/untrusted: 51 sampling gaps (>6s hole or <20 samples), 106 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.68, typical gap $5.77, worst $109.38
- Coinbase would have named the wrong winner: 81/2460 (3.3%)
- Rounds settling within $10 of the target: 291, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 723, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1249, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 382 (goal: 300)
- Simulated paper trades: 114 · no-trade (expired/unconfirmed): 268
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/114 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -144.21 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 388
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 192/382 | 190 | 0 | +128.81 |
| 10s | 182/382 | 200 | 0 | +104.14 |
| 20s | 158/382 | 224 | 0 | +30.04 |
| 30s | 114/382 | 268 | 0 | -144.21 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 239 · loops: 394286 · loops over 5s: 20 (0.01%)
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
