---
polybot_auto: true
updated: 2026-12-17 18:46 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-17 18:07 UTC | 29253 checkpoints logged | 27754 graded | 5952 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5904 settled rounds observed · 817 alerts (801 delivered) · **211 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5636 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 561
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1586 on 5904 rounds -> model sharper
3. **Simulated profit after fees:** -155.99 on 211 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.34 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 211 trades at the live 0.11 coefficient -174.17 · zero fee -40.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 399/801 · 10s 360/801 · 20s 305/801 · 30s 211/801
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 564 runs, stalls over 5s 54/930450 loops, longest BTC price gap 21.8s · checks with no market quote 1385/28981 (book fallback used 10883) · bad close samples 119 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 211/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 211/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 491/799 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 211 tickets at every delay (right 92/211): 5s -225.36 · 10s -231.53 · 20s -225.12 · 30s -155.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 188, of which right 131/188. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5271 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5231 | 66.0% | 65.7% | +0.002 | -0.010 to +0.015 | $+126.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 5234 | 68.0% | 68.0% | +0.000 | -0.012 to +0.013 | $+11.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2577 | 44.1% | 37.8% | +0.063 | +0.046 to +0.080 | $+1627.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 978 | 63.6% | 50.6% | +0.130 | +0.100 to +0.160 | $+1271.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (5545 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5492 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+724.09 | PASSES |
| Lean (bet the side BTC is on now) | 5498 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+298.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3151 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1413.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 588 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+695.56 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1882 -> **model is sharper**

## 3:00 left (5608 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5527 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1380.08 | PASSES |
| Lean (bet the side BTC is on now) | 5535 | 75.8% | 75.4% | +0.004 | -0.007 to +0.015 | $+222.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3515 | 31.7% | 27.8% | +0.040 | +0.027 to +0.053 | $+1392.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 201 | 84.1% | 72.1% | +0.119 | +0.068 to +0.171 | $+239.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1689 -> **model is sharper**

## 2:00 left (5692 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5311 | 62.0% | 59.7% | +0.023 | +0.013 to +0.033 | $+1212.82 | PASSES |
| Lean (bet the side BTC is on now) | 5225 | 82.4% | 80.3% | +0.021 | +0.011 to +0.031 | $+1102.71 | PASSES |
| Edge (model beats the ask by 3c+) | 4263 | 21.5% | 19.4% | +0.021 | +0.011 to +0.031 | $+893.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 152 | 92.1% | 72.7% | +0.194 | +0.150 to +0.238 | $+294.33 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1286 -> **model is sharper**

## 1:00 left (5638 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4195 | 49.3% | 46.5% | +0.028 | +0.019 to +0.037 | $+1176.45 | PASSES |
| Lean (bet the side BTC is on now) | 3486 | 86.8% | 81.9% | +0.048 | +0.037 to +0.059 | $+1686.11 | PASSES |
| Edge (model beats the ask by 3c+) | 4971 | 14.8% | 11.7% | +0.030 | +0.023 to +0.038 | $+1513.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0817 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5918, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5917, bias $-2.71, sd $32.15 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6763 | 3451 | 55% | 57% |
| 60%-70% | 6270 | 3771 | 65% | 70% |
| 70%-80% | 4964 | 3355 | 75% | 83% |
| 80%-90% | 9746 | 4441 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5904 | 27574 | 0.1548 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5952 (5904 with decision logging, v16+)
- Markets with a signal: 1753
- Alerts attempted: 817 · delivered: 801 · delivery failed: 16
- Simulated fills (quote available, size not verified): 211
- Expired alerts: 590 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 719 markets, would have won 492, +676.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 303 markets, would have won 244, +833.29 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 750/801 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6197 · valid comparisons: 5636
- Missing/untrusted: 119 sampling gaps (>6s hole or <20 samples), 404 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.23, worst $359.05
- Coinbase would have named the wrong winner: 125/5636 (2.2%)
- Rounds settling within $10 of the target: 639, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1559, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2758, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 799 (goal: 300)
- Simulated paper trades: 211 · no-trade (expired/unconfirmed): 588
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/211 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -155.99 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 817
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 399/799 | 400 | 0 | +591.63 |
| 10s | 360/799 | 439 | 0 | +488.85 |
| 20s | 305/799 | 494 | 0 | +206.13 |
| 30s | 211/799 | 588 | 0 | -155.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 564 · loops: 930450 · loops over 5s: 54 (0.01%)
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
