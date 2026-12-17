# polybot report

Updated 2026-12-17 14:19 UTC | 29047 checkpoints logged | 27618 graded | 5911 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5863 settled rounds observed · 812 alerts (796 delivered) · **210 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5597 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 556
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5863 rounds -> model sharper
3. **Simulated profit after fees:** -145.52 on 210 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 210 trades at the live 0.11 coefficient -163.62 · zero fee -30.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 396/796 · 10s 359/796 · 20s 304/796 · 30s 210/796
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 560 runs, stalls over 5s 54/923850 loops, longest BTC price gap 21.8s · checks with no market quote 1320/28775 (book fallback used 10857) · bad close samples 118 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 210/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 210/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 489/795 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 210 tickets at every delay (right 92/210): 5s -214.89 · 10s -221.06 · 20s -214.65 · 30s -145.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 186, of which right 130/186. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5254 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5214 | 66.0% | 65.8% | +0.003 | -0.010 to +0.015 | $+132.05 | NO EDGE |
| Lean (bet the side BTC is on now) | 5217 | 67.9% | 68.0% | -0.000 | -0.013 to +0.012 | $-16.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2567 | 44.2% | 37.8% | +0.064 | +0.046 to +0.081 | $+1633.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 972 | 63.8% | 50.6% | +0.132 | +0.102 to +0.161 | $+1278.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2095 -> **model is sharper**

## 3:30 left (5526 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5473 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+730.87 | PASSES |
| Lean (bet the side BTC is on now) | 5479 | 72.6% | 72.1% | +0.006 | -0.006 to +0.017 | $+304.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3141 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1418.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 587 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+692.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1882 -> **model is sharper**

## 3:00 left (5587 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5506 | 66.1% | 63.6% | +0.025 | +0.015 to +0.036 | $+1400.95 | PASSES |
| Lean (bet the side BTC is on now) | 5514 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+241.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3503 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1375.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 201 | 84.1% | 72.1% | +0.119 | +0.068 to +0.171 | $+239.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1687 -> **model is sharper**

## 2:00 left (5652 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5273 | 62.0% | 59.7% | +0.022 | +0.013 to +0.032 | $+1173.11 | PASSES |
| Lean (bet the side BTC is on now) | 5188 | 82.5% | 80.3% | +0.021 | +0.011 to +0.031 | $+1098.62 | PASSES |
| Edge (model beats the ask by 3c+) | 4232 | 21.3% | 19.4% | +0.020 | +0.010 to +0.030 | $+830.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 92.0% | 72.8% | +0.192 | +0.147 to +0.236 | $+287.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1281 -> **model is sharper**

## 1:00 left (5599 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4164 | 49.3% | 46.5% | +0.027 | +0.018 to +0.037 | $+1136.66 | PASSES |
| Lean (bet the side BTC is on now) | 3457 | 86.8% | 82.0% | +0.048 | +0.037 to +0.059 | $+1667.73 | PASSES |
| Edge (model beats the ask by 3c+) | 4936 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1483.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5877, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5876, bias $-2.75, sd $32.16 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6723 | 3432 | 55% | 57% |
| 60%-70% | 6245 | 3750 | 65% | 70% |
| 70%-80% | 4951 | 3344 | 75% | 83% |
| 80%-90% | 9688 | 4412 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5863 | 27438 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5911 (5863 with decision logging, v16+)
- Markets with a signal: 1745
- Alerts attempted: 812 · delivered: 796 · delivery failed: 16
- Simulated fills (quote available, size not verified): 210
- Expired alerts: 586 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 716 markets, would have won 490, +674.39 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 302 markets, would have won 243, +829.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 745/796 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6153 · valid comparisons: 5597
- Missing/untrusted: 118 sampling gaps (>6s hole or <20 samples), 400 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.25, worst $359.05
- Coinbase would have named the wrong winner: 125/5597 (2.2%)
- Rounds settling within $10 of the target: 635, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1548, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2736, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 795 (goal: 300)
- Simulated paper trades: 210 · no-trade (expired/unconfirmed): 585
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/210 = 44% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -145.52 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 812
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 396/795 | 399 | 0 | +607.12 |
| 10s | 359/795 | 436 | 0 | +499.32 |
| 20s | 304/795 | 491 | 0 | +216.60 |
| 30s | 210/795 | 585 | 0 | -145.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 560 · loops: 923850 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
