# polybot report

Updated 2026-12-17 15:16 UTC | 29097 checkpoints logged | 27648 graded | 5920 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5872 settled rounds observed · 813 alerts (797 delivered) · **210 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5606 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 558
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5872 rounds -> model sharper
3. **Simulated profit after fees:** -145.52 on 210 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 210 trades at the live 0.11 coefficient -163.62 · zero fee -30.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 397/797 · 10s 359/797 · 20s 304/797 · 30s 210/797
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 561 runs, stalls over 5s 54/925500 loops, longest BTC price gap 21.8s · checks with no market quote 1338/28825 (book fallback used 10865) · bad close samples 119 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 210/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 210/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 489/796 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 210 tickets at every delay (right 92/210): 5s -214.89 · 10s -221.06 · 20s -214.65 · 30s -145.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 187, of which right 130/187. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5258 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5218 | 66.0% | 65.8% | +0.002 | -0.010 to +0.015 | $+127.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 5221 | 67.9% | 68.0% | -0.000 | -0.013 to +0.012 | $-12.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2569 | 44.1% | 37.8% | +0.063 | +0.046 to +0.080 | $+1625.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 974 | 63.7% | 50.6% | +0.130 | +0.101 to +0.160 | $+1270.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2095 -> **model is sharper**

## 3:30 left (5530 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5477 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+724.54 | PASSES |
| Lean (bet the side BTC is on now) | 5483 | 72.6% | 72.1% | +0.005 | -0.006 to +0.017 | $+298.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3144 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1418.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 587 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+692.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1882 -> **model is sharper**

## 3:00 left (5591 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5510 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1389.93 | PASSES |
| Lean (bet the side BTC is on now) | 5518 | 75.8% | 75.4% | +0.004 | -0.007 to +0.015 | $+230.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3505 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1382.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 201 | 84.1% | 72.1% | +0.119 | +0.068 to +0.171 | $+239.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1688 -> **model is sharper**

## 2:00 left (5661 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5282 | 61.9% | 59.7% | +0.022 | +0.012 to +0.032 | $+1170.76 | PASSES |
| Lean (bet the side BTC is on now) | 5196 | 82.4% | 80.3% | +0.021 | +0.011 to +0.031 | $+1102.40 | PASSES |
| Edge (model beats the ask by 3c+) | 4238 | 21.3% | 19.4% | +0.020 | +0.010 to +0.030 | $+833.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 92.0% | 72.8% | +0.192 | +0.147 to +0.236 | $+287.85 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1281 -> **model is sharper**

## 1:00 left (5608 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4171 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1147.77 | PASSES |
| Lean (bet the side BTC is on now) | 3464 | 86.8% | 82.0% | +0.048 | +0.037 to +0.059 | $+1670.07 | PASSES |
| Edge (model beats the ask by 3c+) | 4944 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1487.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5886, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5885, bias $-2.76, sd $32.15 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6736 | 3437 | 55% | 57% |
| 60%-70% | 6248 | 3753 | 65% | 70% |
| 70%-80% | 4953 | 3345 | 75% | 83% |
| 80%-90% | 9700 | 4418 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5872 | 27468 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5920 (5872 with decision logging, v16+)
- Markets with a signal: 1747
- Alerts attempted: 813 · delivered: 797 · delivery failed: 16
- Simulated fills (quote available, size not verified): 210
- Expired alerts: 587 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 716 markets, would have won 490, +674.39 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 302 markets, would have won 243, +829.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 746/797 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6164 · valid comparisons: 5606
- Missing/untrusted: 119 sampling gaps (>6s hole or <20 samples), 401 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.25, worst $359.05
- Coinbase would have named the wrong winner: 125/5606 (2.2%)
- Rounds settling within $10 of the target: 636, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1550, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2742, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 796 (goal: 300)
- Simulated paper trades: 210 · no-trade (expired/unconfirmed): 586
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/210 = 44% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -145.52 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 813
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 397/796 | 399 | 0 | +596.58 |
| 10s | 359/796 | 437 | 0 | +499.32 |
| 20s | 304/796 | 492 | 0 | +216.60 |
| 30s | 210/796 | 586 | 0 | -145.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 561 · loops: 925500 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
