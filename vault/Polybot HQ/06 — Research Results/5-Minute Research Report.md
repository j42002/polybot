---
polybot_auto: true
updated: 2026-12-18 05:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-18 05:30 UTC | 29831 checkpoints logged | 28155 graded | 6069 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6021 settled rounds observed · 826 alerts (810 delivered) · **213 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 126/5750 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 579
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1583 on 6021 rounds -> model sharper
3. **Simulated profit after fees:** -177.00 on 213 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 213 trades at the live 0.11 coefficient -195.34 · zero fee -60.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 405/810 · 10s 365/810 · 20s 307/810 · 30s 213/810
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 576 runs, stalls over 5s 54/950250 loops, longest BTC price gap 21.8s · checks with no market quote 1563/29559 (book fallback used 10933) · bad close samples 121 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 213/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 213/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 497/808 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 213 tickets at every delay (right 92/213): 5s -246.42 · 10s -252.59 · 20s -246.13 · 30s -177.00. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 192, of which right 134/192. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5322 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5282 | 65.9% | 65.7% | +0.002 | -0.010 to +0.014 | $+111.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 5285 | 68.0% | 67.9% | +0.001 | -0.011 to +0.013 | $+58.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2607 | 44.2% | 37.9% | +0.063 | +0.046 to +0.080 | $+1632.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 993 | 63.6% | 50.6% | +0.130 | +0.101 to +0.160 | $+1294.59 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2093 -> **model is sharper**

## 3:30 left (5602 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5549 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+721.69 | PASSES |
| Lean (bet the side BTC is on now) | 5555 | 72.6% | 72.1% | +0.006 | -0.006 to +0.017 | $+305.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3176 | 36.9% | 32.4% | +0.045 | +0.030 to +0.060 | $+1429.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 594 | 63.0% | 51.1% | +0.119 | +0.081 to +0.156 | $+704.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1882 -> **model is sharper**

## 3:00 left (5673 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5592 | 66.2% | 63.7% | +0.026 | +0.015 to +0.036 | $+1428.60 | PASSES |
| Lean (bet the side BTC is on now) | 5600 | 75.9% | 75.4% | +0.005 | -0.006 to +0.016 | $+275.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3556 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1415.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 206 | 84.5% | 72.3% | +0.122 | +0.072 to +0.172 | $+251.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1685 -> **model is sharper**

## 2:00 left (5807 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5416 | 61.9% | 59.6% | +0.023 | +0.014 to +0.033 | $+1251.83 | PASSES |
| Lean (bet the side BTC is on now) | 5330 | 82.4% | 80.3% | +0.021 | +0.012 to +0.031 | $+1133.90 | PASSES |
| Edge (model beats the ask by 3c+) | 4354 | 21.4% | 19.3% | +0.020 | +0.011 to +0.030 | $+891.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 91.6% | 72.7% | +0.189 | +0.144 to +0.234 | $+290.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1285 -> **model is sharper**

## 1:00 left (5751 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4282 | 49.2% | 46.4% | +0.028 | +0.019 to +0.038 | $+1216.29 | PASSES |
| Lean (bet the side BTC is on now) | 3553 | 86.7% | 81.9% | +0.048 | +0.037 to +0.059 | $+1709.46 | PASSES |
| Edge (model beats the ask by 3c+) | 5066 | 14.8% | 11.8% | +0.030 | +0.023 to +0.038 | $+1544.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0818 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6035, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6034, bias $-2.67, sd $31.96 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6847 | 3501 | 55% | 58% |
| 60%-70% | 6339 | 3824 | 65% | 70% |
| 70%-80% | 5032 | 3402 | 75% | 83% |
| 80%-90% | 9926 | 4525 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6021 | 27975 | 0.1545 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6069 (6021 with decision logging, v16+)
- Markets with a signal: 1777
- Alerts attempted: 826 · delivered: 810 · delivery failed: 16
- Simulated fills (quote available, size not verified): 213
- Expired alerts: 597 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 730 markets, would have won 500, +689.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 309 markets, would have won 249, +853.30 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 759/810 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6329 · valid comparisons: 5750
- Missing/untrusted: 121 sampling gaps (>6s hole or <20 samples), 420 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.72, typical gap $7.17, worst $359.05
- Coinbase would have named the wrong winner: 126/5750 (2.2%)
- Rounds settling within $10 of the target: 646, wrong winner 120 (19%)
- Rounds settling within $25 of the target: 1587, wrong winner 126 (8%)
- Rounds settling within $50 of the target: 2813, wrong winner 126 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 808 (goal: 300)
- Simulated paper trades: 213 · no-trade (expired/unconfirmed): 595
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/213 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -177.00 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 826
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 405/808 | 403 | 0 | +584.45 |
| 10s | 365/808 | 443 | 0 | +476.62 |
| 20s | 307/808 | 501 | 0 | +185.12 |
| 30s | 213/808 | 595 | 0 | -177.00 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 576 · loops: 950250 · loops over 5s: 54 (0.01%)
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
