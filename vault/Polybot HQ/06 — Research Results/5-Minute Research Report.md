---
polybot_auto: true
updated: 2026-12-17 22:28 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-17 21:55 UTC | 29412 checkpoints logged | 27848 graded | 5984 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5936 settled rounds observed · 819 alerts (803 delivered) · **211 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5668 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 573
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5936 rounds -> model sharper
3. **Simulated profit after fees:** -155.99 on 211 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 211 trades at the live 0.11 coefficient -174.17 · zero fee -40.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 400/803 · 10s 361/803 · 20s 305/803 · 30s 211/803
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 568 runs, stalls over 5s 54/937050 loops, longest BTC price gap 21.8s · checks with no market quote 1454/29140 (book fallback used 10905) · bad close samples 120 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 211/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 211/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 493/802 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 211 tickets at every delay (right 92/211): 5s -225.36 · 10s -231.53 · 20s -225.12 · 30s -155.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 189, of which right 131/189. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5280 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5240 | 66.0% | 65.7% | +0.002 | -0.010 to +0.015 | $+115.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 5243 | 68.0% | 67.9% | +0.000 | -0.012 to +0.013 | $+23.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2581 | 44.2% | 37.8% | +0.063 | +0.046 to +0.080 | $+1635.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 980 | 63.7% | 50.6% | +0.131 | +0.101 to +0.160 | $+1281.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (5554 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5501 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+736.26 | PASSES |
| Lean (bet the side BTC is on now) | 5507 | 72.6% | 72.0% | +0.006 | -0.006 to +0.017 | $+309.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3155 | 36.8% | 32.3% | +0.045 | +0.030 to +0.059 | $+1404.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 590 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+695.29 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1881 -> **model is sharper**

## 3:00 left (5620 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5539 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1380.49 | PASSES |
| Lean (bet the side BTC is on now) | 5547 | 75.8% | 75.4% | +0.004 | -0.007 to +0.015 | $+230.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3524 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1388.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 202 | 84.2% | 72.1% | +0.120 | +0.069 to +0.171 | $+242.81 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1688 -> **model is sharper**

## 2:00 left (5724 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5341 | 61.8% | 59.6% | +0.022 | +0.013 to +0.032 | $+1192.67 | PASSES |
| Lean (bet the side BTC is on now) | 5255 | 82.4% | 80.3% | +0.021 | +0.012 to +0.031 | $+1127.37 | PASSES |
| Edge (model beats the ask by 3c+) | 4289 | 21.5% | 19.4% | +0.021 | +0.011 to +0.031 | $+903.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 153 | 92.2% | 72.7% | +0.195 | +0.151 to +0.238 | $+297.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1287 -> **model is sharper**

## 1:00 left (5670 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4222 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1170.93 | PASSES |
| Lean (bet the side BTC is on now) | 3507 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1702.32 | PASSES |
| Edge (model beats the ask by 3c+) | 4997 | 14.8% | 11.8% | +0.031 | +0.024 to +0.038 | $+1531.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0818 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5950, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5949, bias $-2.69, sd $32.10 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6785 | 3467 | 55% | 58% |
| 60%-70% | 6293 | 3786 | 65% | 70% |
| 70%-80% | 4975 | 3363 | 75% | 83% |
| 80%-90% | 9784 | 4462 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5936 | 27668 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5984 (5936 with decision logging, v16+)
- Markets with a signal: 1758
- Alerts attempted: 819 · delivered: 803 · delivery failed: 16
- Simulated fills (quote available, size not verified): 211
- Expired alerts: 592 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 720 markets, would have won 493, +680.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 304 markets, would have won 245, +838.56 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 752/803 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6241 · valid comparisons: 5668
- Missing/untrusted: 120 sampling gaps (>6s hole or <20 samples), 415 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.75, typical gap $7.21, worst $359.05
- Coinbase would have named the wrong winner: 125/5668 (2.2%)
- Rounds settling within $10 of the target: 642, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1569, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2779, wrong winner 125 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 802 (goal: 300)
- Simulated paper trades: 211 · no-trade (expired/unconfirmed): 591
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/211 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -155.99 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 819
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 400/802 | 402 | 0 | +581.18 |
| 10s | 361/802 | 441 | 0 | +478.40 |
| 20s | 305/802 | 497 | 0 | +206.13 |
| 30s | 211/802 | 591 | 0 | -155.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 568 · loops: 937050 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
