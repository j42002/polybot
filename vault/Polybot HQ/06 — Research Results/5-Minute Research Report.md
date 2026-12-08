---
polybot_auto: true
updated: 2026-12-08 01:29 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-08 00:43 UTC | 16780 checkpoints logged | 16174 graded | 3419 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3371 settled rounds observed · 512 alerts (505 delivered) · **130 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 89/3220 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 272
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1584 on 3371 rounds -> model sharper
3. **Simulated profit after fees:** -177.29 on 130 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.35 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 130 trades at the live 0.11 coefficient -188.40 · zero fee -107.00. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 229/505 · 10s 214/505 · 20s 180/505 · 30s 130/505
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 318 runs, stalls over 5s 24/524626 loops, longest BTC price gap 21.8s · checks with no market quote 495/16508 (book fallback used 6317) · bad close samples 69 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 130/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 130/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 305/504 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 130 tickets at every delay (right 54/130): 5s -196.45 · 10s -201.65 · 20s -186.35 · 30s -177.29. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 99, of which right 70/99. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3093 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3056 | 66.6% | 65.4% | +0.011 | -0.005 to +0.028 | $+350.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 3059 | 67.7% | 67.6% | +0.001 | -0.015 to +0.017 | $+31.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1580 | 45.4% | 38.5% | +0.069 | +0.047 to +0.091 | $+1091.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 644 | 63.0% | 50.6% | +0.124 | +0.087 to +0.161 | $+801.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2110 -> **model is sharper**

## 3:30 left (3267 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3219 | 66.4% | 64.5% | +0.020 | +0.005 to +0.034 | $+629.16 | PASSES |
| Lean (bet the side BTC is on now) | 3225 | 72.9% | 71.8% | +0.011 | -0.004 to +0.026 | $+358.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1887 | 37.8% | 33.1% | +0.047 | +0.028 to +0.066 | $+882.03 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 363 | 62.8% | 51.5% | +0.113 | +0.065 to +0.162 | $+411.42 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1867 -> **model is sharper**

## 3:00 left (3291 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3227 | 67.2% | 64.2% | +0.030 | +0.016 to +0.044 | $+981.53 | PASSES |
| Lean (bet the side BTC is on now) | 3231 | 75.9% | 75.5% | +0.004 | -0.010 to +0.018 | $+125.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2101 | 31.6% | 28.1% | +0.034 | +0.018 to +0.051 | $+722.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 133 | 87.2% | 72.2% | +0.151 | +0.093 to +0.208 | $+200.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1661 -> **model is sharper**

## 2:00 left (3285 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3028 | 60.7% | 59.2% | +0.015 | +0.002 to +0.027 | $+444.29 | PASSES |
| Lean (bet the side BTC is on now) | 2967 | 81.9% | 80.3% | +0.016 | +0.003 to +0.029 | $+471.23 | PASSES |
| Edge (model beats the ask by 3c+) | 2481 | 20.8% | 19.3% | +0.015 | +0.002 to +0.028 | $+370.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1278 -> **market is sharper**

## 1:00 left (3238 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2369 | 49.2% | 45.8% | +0.034 | +0.022 to +0.046 | $+803.22 | PASSES |
| Lean (bet the side BTC is on now) | 1935 | 86.3% | 81.3% | +0.049 | +0.034 to +0.064 | $+952.81 | PASSES |
| Edge (model beats the ask by 3c+) | 2855 | 14.8% | 11.7% | +0.031 | +0.022 to +0.040 | $+881.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0820 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3388, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3387, bias $-4.52, sd $37.95 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3953 | 2002 | 55% | 56% |
| 60%-70% | 3546 | 2145 | 65% | 71% |
| 70%-80% | 2907 | 1938 | 75% | 82% |
| 80%-90% | 5757 | 2553 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3371 | 15994 | 0.1546 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3419 (3371 with decision logging, v16+)
- Markets with a signal: 1110
- Alerts attempted: 512 · delivered: 505 · delivery failed: 7
- Simulated fills (quote available, size not verified): 130
- Expired alerts: 375 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 441 markets, would have won 299, +385.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 465/505 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3492 · valid comparisons: 3220
- Missing/untrusted: 69 sampling gaps (>6s hole or <20 samples), 171 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-4.07, typical gap $8.40, worst $359.05
- Coinbase would have named the wrong winner: 89/3220 (2.8%)
- Rounds settling within $10 of the target: 336, wrong winner 83 (25%)
- Rounds settling within $25 of the target: 843, wrong winner 89 (11%)
- Rounds settling within $50 of the target: 1480, wrong winner 89 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 504 (goal: 300)
- Simulated paper trades: 130 · no-trade (expired/unconfirmed): 374
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 54/130 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -177.29 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 512
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 229/504 | 275 | 0 | +241.02 |
| 10s | 214/504 | 290 | 0 | +190.04 |
| 20s | 180/504 | 324 | 0 | +2.51 |
| 30s | 130/504 | 374 | 0 | -177.29 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 318 · loops: 524626 · loops over 5s: 24 (0.00%)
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
