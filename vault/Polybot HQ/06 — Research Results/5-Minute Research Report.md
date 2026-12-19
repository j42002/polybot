---
polybot_auto: true
updated: 2026-12-19 09:37 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 09:04 UTC | 31349 checkpoints logged | 29204 graded | 6375 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6327 settled rounds observed · 845 alerts (829 delivered) · **218 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6043 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 603
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1571 on 6327 rounds -> model sharper
3. **Simulated profit after fees:** -204.89 on 218 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.51 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 218 trades at the live 0.11 coefficient -223.69 · zero fee -85.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 413/829 · 10s 372/829 · 20s 312/829 · 30s 218/829
5. **Max drawdown:** -253.02
6. **Loop health and missing data:** 605 runs, stalls over 5s 60/998088 loops, longest BTC price gap 21.8s · checks with no market quote 2035/31077 (book fallback used 11091) · bad close samples 127 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 218/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 218/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 510/828 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 218 tickets at every delay (right 93/218): 5s -272.91 · 10s -280.48 · 20s -274.02 · 30s -204.89. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 195, of which right 136/195. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5447 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5407 | 66.0% | 65.7% | +0.004 | -0.009 to +0.016 | $+191.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 5410 | 68.1% | 67.9% | +0.002 | -0.010 to +0.015 | $+130.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2665 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1648.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1019 | 63.6% | 50.6% | +0.130 | +0.101 to +0.159 | $+1324.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2089 -> **model is sharper**

## 3:30 left (5756 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5703 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+742.26 | PASSES |
| Lean (bet the side BTC is on now) | 5709 | 72.8% | 72.0% | +0.007 | -0.004 to +0.019 | $+423.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3258 | 37.0% | 32.5% | +0.045 | +0.031 to +0.060 | $+1473.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 614 | 63.2% | 51.0% | +0.122 | +0.085 to +0.159 | $+747.43 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5848 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5767 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1445.75 | PASSES |
| Lean (bet the side BTC is on now) | 5775 | 75.9% | 75.4% | +0.005 | -0.005 to +0.016 | $+310.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3668 | 31.6% | 27.8% | +0.038 | +0.025 to +0.050 | $+1376.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 211 | 84.4% | 72.3% | +0.121 | +0.071 to +0.170 | $+254.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1679 -> **model is sharper**

## 2:00 left (6107 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5704 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1328.13 | PASSES |
| Lean (bet the side BTC is on now) | 5612 | 82.6% | 80.3% | +0.023 | +0.014 to +0.033 | $+1307.71 | PASSES |
| Edge (model beats the ask by 3c+) | 4577 | 21.3% | 19.4% | +0.019 | +0.009 to +0.028 | $+866.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 168 | 91.7% | 72.8% | +0.189 | +0.146 to +0.231 | $+317.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1275 -> **model is sharper**

## 1:00 left (6046 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4507 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1310.35 | PASSES |
| Lean (bet the side BTC is on now) | 3739 | 86.9% | 81.9% | +0.050 | +0.039 to +0.061 | $+1870.29 | PASSES |
| Edge (model beats the ask by 3c+) | 5329 | 14.7% | 11.8% | +0.030 | +0.023 to +0.037 | $+1587.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0880 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6341, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6340, bias $-2.45, sd $31.81 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7062 | 3623 | 55% | 58% |
| 60%-70% | 6532 | 3957 | 65% | 70% |
| 70%-80% | 5209 | 3536 | 75% | 83% |
| 80%-90% | 10390 | 4767 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6327 | 29024 | 0.1534 | 0.1571 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6375 (6327 with decision logging, v16+)
- Markets with a signal: 1835
- Alerts attempted: 845 · delivered: 829 · delivery failed: 16
- Simulated fills (quote available, size not verified): 218
- Expired alerts: 611 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 760 markets, would have won 524, +741.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 322 markets, would have won 257, +864.31 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 778/829 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6646 · valid comparisons: 6043
- Missing/untrusted: 127 sampling gaps (>6s hole or <20 samples), 438 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.66, typical gap $7.02, worst $359.05
- Coinbase would have named the wrong winner: 127/6043 (2.1%)
- Rounds settling within $10 of the target: 676, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1667, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2963, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 828 (goal: 300)
- Simulated paper trades: 218 · no-trade (expired/unconfirmed): 610
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/218 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -204.89 at $10 a trade · max drawdown: -253.02

## Ticket speed (measured, not assumed)

- Tickets: 845
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 413/828 | 415 | 0 | +566.17 |
| 10s | 372/828 | 456 | 0 | +467.39 |
| 20s | 312/828 | 516 | 0 | +157.23 |
| 30s | 218/828 | 610 | 0 | -204.89 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 605 · loops: 998088 · loops over 5s: 60 (0.01%)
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
