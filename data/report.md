# polybot report

Updated 2026-12-08 08:18 UTC | 17199 checkpoints logged | 16569 graded | 3504 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3456 settled rounds observed · 522 alerts (515 delivered) · **136 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3302 valid rounds (2.7%) where Coinbase points at the wrong winner · missing 278
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1580 on 3456 rounds -> model sharper
3. **Simulated profit after fees:** -154.11 on 136 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.12 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 136 trades at the live 0.11 coefficient -165.76 · zero fee -80.38. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 237/515 · 10s 222/515 · 20s 187/515 · 30s 136/515
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 326 runs, stalls over 5s 24/537826 loops, longest BTC price gap 21.8s · checks with no market quote 518/16927 (book fallback used 6482) · bad close samples 70 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 136/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 136/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 310/514 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 136 tickets at every delay (right 57/136): 5s -187.05 · 10s -192.11 · 20s -176.81 · 30s -154.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3163 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3126 | 66.5% | 65.4% | +0.011 | -0.005 to +0.027 | $+331.48 | NO EDGE |
| Lean (bet the side BTC is on now) | 3129 | 67.8% | 67.7% | +0.001 | -0.015 to +0.017 | $+35.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1600 | 45.2% | 38.4% | +0.068 | +0.046 to +0.090 | $+1090.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 651 | 63.0% | 50.6% | +0.124 | +0.087 to +0.161 | $+808.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2108 -> **model is sharper**

## 3:30 left (3349 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3301 | 66.4% | 64.5% | +0.019 | +0.004 to +0.034 | $+628.17 | PASSES |
| Lean (bet the side BTC is on now) | 3307 | 72.9% | 71.8% | +0.011 | -0.003 to +0.026 | $+370.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1937 | 37.7% | 33.0% | +0.047 | +0.028 to +0.066 | $+911.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 373 | 62.7% | 51.4% | +0.114 | +0.066 to +0.161 | $+424.03 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1868 -> **model is sharper**

## 3:00 left (3372 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3308 | 67.4% | 64.2% | +0.032 | +0.018 to +0.046 | $+1058.34 | PASSES |
| Lean (bet the side BTC is on now) | 3312 | 75.8% | 75.5% | +0.003 | -0.011 to +0.017 | $+104.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2151 | 31.6% | 28.0% | +0.035 | +0.019 to +0.052 | $+757.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 135 | 87.4% | 72.1% | +0.153 | +0.096 to +0.210 | $+206.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1663 -> **model is sharper**

## 2:00 left (3367 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3104 | 60.7% | 59.1% | +0.016 | +0.003 to +0.028 | $+485.16 | PASSES |
| Lean (bet the side BTC is on now) | 3041 | 82.2% | 80.3% | +0.019 | +0.006 to +0.032 | $+573.89 | PASSES |
| Edge (model beats the ask by 3c+) | 2543 | 20.6% | 19.3% | +0.014 | +0.001 to +0.027 | $+354.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 85 | 89.4% | 72.7% | +0.167 | +0.100 to +0.233 | $+141.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1270 -> **market is sharper**

## 1:00 left (3318 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2431 | 49.2% | 45.9% | +0.033 | +0.020 to +0.045 | $+791.19 | PASSES |
| Lean (bet the side BTC is on now) | 1985 | 86.3% | 81.3% | +0.050 | +0.035 to +0.065 | $+993.48 | PASSES |
| Edge (model beats the ask by 3c+) | 2922 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+873.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0816 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3473, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3472, bias $-4.46, sd $37.60 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4058 | 2054 | 55% | 57% |
| 60%-70% | 3630 | 2191 | 65% | 71% |
| 70%-80% | 2972 | 1984 | 75% | 82% |
| 80%-90% | 5898 | 2615 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3456 | 16389 | 0.1543 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3504 (3456 with decision logging, v16+)
- Markets with a signal: 1128
- Alerts attempted: 522 · delivered: 515 · delivery failed: 7
- Simulated fills (quote available, size not verified): 136
- Expired alerts: 379 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 449 markets, would have won 305, +402.95 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 216 markets, would have won 172, +586.47 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 474/515 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3580 · valid comparisons: 3302
- Missing/untrusted: 70 sampling gaps (>6s hole or <20 samples), 176 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.92, typical gap $8.36, worst $359.05
- Coinbase would have named the wrong winner: 90/3302 (2.7%)
- Rounds settling within $10 of the target: 343, wrong winner 84 (24%)
- Rounds settling within $25 of the target: 860, wrong winner 90 (10%)
- Rounds settling within $50 of the target: 1513, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 514 (goal: 300)
- Simulated paper trades: 136 · no-trade (expired/unconfirmed): 378
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 57/136 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -154.11 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 522
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1581 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 237/514 | 277 | 0 | +251.13 |
| 10s | 222/514 | 292 | 0 | +200.29 |
| 20s | 187/514 | 327 | 0 | +23.28 |
| 30s | 136/514 | 378 | 0 | -154.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 326 · loops: 537826 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
