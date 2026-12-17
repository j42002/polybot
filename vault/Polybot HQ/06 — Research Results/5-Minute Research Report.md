---
polybot_auto: true
updated: 2026-12-17 18:03 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-17 17:10 UTC | 29203 checkpoints logged | 27720 graded | 5942 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5894 settled rounds observed · 814 alerts (798 delivered) · **210 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5627 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 559
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1587 on 5894 rounds -> model sharper
3. **Simulated profit after fees:** -145.52 on 210 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 210 trades at the live 0.11 coefficient -163.62 · zero fee -30.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 397/798 · 10s 359/798 · 20s 304/798 · 30s 210/798
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 563 runs, stalls over 5s 54/928800 loops, longest BTC price gap 21.8s · checks with no market quote 1373/28931 (book fallback used 10876) · bad close samples 119 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 210/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 210/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 490/797 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 210 tickets at every delay (right 92/210): 5s -214.89 · 10s -221.06 · 20s -214.65 · 30s -145.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 187, of which right 130/187. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5267 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5227 | 66.0% | 65.8% | +0.003 | -0.010 to +0.015 | $+135.96 | NO EDGE |
| Lean (bet the side BTC is on now) | 5230 | 68.0% | 68.0% | +0.000 | -0.012 to +0.012 | $+4.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2574 | 44.1% | 37.8% | +0.063 | +0.046 to +0.081 | $+1632.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 975 | 63.7% | 50.6% | +0.131 | +0.101 to +0.161 | $+1276.55 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2094 -> **model is sharper**

## 3:30 left (5540 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5487 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+723.91 | PASSES |
| Lean (bet the side BTC is on now) | 5493 | 72.6% | 72.1% | +0.005 | -0.006 to +0.017 | $+289.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3148 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1412.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 587 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+692.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1882 -> **model is sharper**

## 3:00 left (5602 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5521 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1369.28 | PASSES |
| Lean (bet the side BTC is on now) | 5529 | 75.7% | 75.4% | +0.004 | -0.007 to +0.015 | $+207.31 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3511 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1391.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 201 | 84.1% | 72.1% | +0.119 | +0.068 to +0.171 | $+239.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1689 -> **model is sharper**

## 2:00 left (5682 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5302 | 62.0% | 59.7% | +0.023 | +0.013 to +0.033 | $+1210.62 | PASSES |
| Lean (bet the side BTC is on now) | 5216 | 82.4% | 80.3% | +0.021 | +0.011 to +0.031 | $+1096.70 | PASSES |
| Edge (model beats the ask by 3c+) | 4256 | 21.5% | 19.4% | +0.021 | +0.011 to +0.031 | $+891.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 151 | 92.1% | 72.8% | +0.193 | +0.148 to +0.237 | $+290.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1287 -> **model is sharper**

## 1:00 left (5629 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4187 | 49.3% | 46.5% | +0.028 | +0.019 to +0.037 | $+1170.46 | PASSES |
| Lean (bet the side BTC is on now) | 3478 | 86.8% | 81.9% | +0.049 | +0.037 to +0.060 | $+1687.79 | PASSES |
| Edge (model beats the ask by 3c+) | 4963 | 14.8% | 11.7% | +0.030 | +0.023 to +0.038 | $+1508.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0817 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5908, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5907, bias $-2.72, sd $32.17 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6758 | 3448 | 55% | 57% |
| 60%-70% | 6260 | 3764 | 65% | 70% |
| 70%-80% | 4959 | 3351 | 75% | 83% |
| 80%-90% | 9732 | 4432 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5894 | 27540 | 0.1548 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5942 (5894 with decision logging, v16+)
- Markets with a signal: 1749
- Alerts attempted: 814 · delivered: 798 · delivery failed: 16
- Simulated fills (quote available, size not verified): 210
- Expired alerts: 588 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 717 markets, would have won 491, +677.39 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 302 markets, would have won 243, +829.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 747/798 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6186 · valid comparisons: 5627
- Missing/untrusted: 119 sampling gaps (>6s hole or <20 samples), 402 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.23, worst $359.05
- Coinbase would have named the wrong winner: 125/5627 (2.2%)
- Rounds settling within $10 of the target: 639, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1558, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2752, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 797 (goal: 300)
- Simulated paper trades: 210 · no-trade (expired/unconfirmed): 587
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/210 = 44% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -145.52 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 814
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 397/797 | 400 | 0 | +596.58 |
| 10s | 359/797 | 438 | 0 | +499.32 |
| 20s | 304/797 | 493 | 0 | +216.60 |
| 30s | 210/797 | 587 | 0 | -145.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 563 · loops: 928800 · loops over 5s: 54 (0.01%)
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
