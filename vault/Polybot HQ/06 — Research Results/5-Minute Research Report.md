---
polybot_auto: true
updated: 2026-12-05 02:10 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 01:36 UTC | 12916 checkpoints logged | 12450 graded | 2635 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2587 settled rounds observed · 398 alerts (392 delivered) · **116 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2500 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 169
2. **Model vs market accuracy (Brier, lower is better):** model 0.1561 vs market 0.1590 on 2587 rounds -> model sharper
3. **Simulated profit after fees:** -165.34 on 116 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.52 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 116 trades at the live 0.11 coefficient -175.27 · zero fee -102.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 195/392 · 10s 185/392 · 20s 160/392 · 30s 116/392
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 243 runs, stalls over 5s 20/400886 loops, longest BTC price gap 21.8s · checks with no market quote 369/12644 (book fallback used 5107) · bad close samples 52 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 116/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 116/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 231/392 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 116 tickets at every delay (right 48/116): 5s -180.07 · 10s -182.16 · 20s -171.78 · 30s -165.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 79, of which right 54/79. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2373 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2361 | 66.8% | 65.5% | +0.013 | -0.006 to +0.031 | $+297.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 2364 | 67.8% | 67.8% | -0.000 | -0.019 to +0.018 | $-2.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1230 | 45.5% | 39.1% | +0.064 | +0.039 to +0.089 | $+787.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 514 | 62.3% | 51.0% | +0.112 | +0.071 to +0.154 | $+576.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2109 -> **model is sharper**

## 3:30 left (2515 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2494 | 65.6% | 64.3% | +0.012 | -0.005 to +0.029 | $+304.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 2500 | 72.4% | 71.8% | +0.006 | -0.011 to +0.023 | $+161.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1468 | 37.4% | 33.3% | +0.041 | +0.019 to +0.063 | $+601.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 279 | 58.8% | 50.8% | +0.080 | +0.023 to +0.137 | $+223.06 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1851 vs market 0.1884 -> **model is sharper**

## 3:00 left (2534 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2502 | 67.3% | 64.0% | +0.033 | +0.017 to +0.049 | $+820.82 | PASSES |
| Lean (bet the side BTC is on now) | 2505 | 75.8% | 75.3% | +0.005 | -0.011 to +0.021 | $+126.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1625 | 32.1% | 28.8% | +0.033 | +0.014 to +0.052 | $+530.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 115 | 86.1% | 71.9% | +0.142 | +0.077 to +0.207 | $+163.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1670 -> **model is sharper**

## 2:00 left (2533 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2349 | 60.9% | 59.5% | +0.014 | -0.001 to +0.028 | $+324.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 2304 | 81.6% | 80.4% | +0.011 | -0.003 to +0.026 | $+264.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1914 | 20.7% | 19.5% | +0.012 | -0.002 to +0.027 | $+233.48 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 67 | 88.1% | 72.6% | +0.154 | +0.075 to +0.234 | $+103.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1287 -> **market is sharper**

## 1:00 left (2495 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1834 | 49.1% | 46.1% | +0.030 | +0.016 to +0.044 | $+547.12 | PASSES |
| Lean (bet the side BTC is on now) | 1505 | 86.0% | 81.5% | +0.045 | +0.028 to +0.062 | $+680.54 | PASSES |
| Edge (model beats the ask by 3c+) | 2223 | 14.4% | 11.6% | +0.028 | +0.017 to +0.038 | $+615.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0846 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2630, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2629, bias $-4.74, sd $36.39 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2970 | 1516 | 55% | 57% |
| 60%-70% | 2726 | 1645 | 65% | 70% |
| 70%-80% | 2270 | 1507 | 75% | 81% |
| 80%-90% | 4473 | 1975 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2587 | 12270 | 0.1561 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2635 (2587 with decision logging, v16+)
- Markets with a signal: 879
- Alerts attempted: 398 · delivered: 392 · delivery failed: 6
- Simulated fills (quote available, size not verified): 116
- Expired alerts: 276 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 349 markets, would have won 229, +213.19 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 178 markets, would have won 139, +458.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 356/392 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2669 · valid comparisons: 2500
- Missing/untrusted: 52 sampling gaps (>6s hole or <20 samples), 109 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.84, typical gap $9.15, worst $359.05
- Coinbase would have named the wrong winner: 81/2500 (3.2%)
- Rounds settling within $10 of the target: 292, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 724, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1255, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 392 (goal: 300)
- Simulated paper trades: 116 · no-trade (expired/unconfirmed): 276
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/116 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -165.34 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 398
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 195/392 | 197 | 0 | +113.71 |
| 10s | 185/392 | 207 | 0 | +89.04 |
| 20s | 160/392 | 232 | 0 | +8.92 |
| 30s | 116/392 | 276 | 0 | -165.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 243 · loops: 400886 · loops over 5s: 20 (0.00%)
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
