---
polybot_auto: true
updated: 2026-12-18 14:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-18 14:03 UTC | 30300 checkpoints logged | 28476 graded | 6165 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6117 settled rounds observed · 831 alerts (815 delivered) · **214 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/5840 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 587
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1581 on 6117 rounds -> model sharper
3. **Simulated profit after fees:** -187.53 on 214 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.46 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 214 trades at the live 0.11 coefficient -205.96 · zero fee -70.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 406/815 · 10s 366/815 · 20s 308/815 · 30s 214/815
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 585 runs, stalls over 5s 59/965092 loops, longest BTC price gap 21.8s · checks with no market quote 1715/30028 (book fallback used 10979) · bad close samples 123 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 214/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 214/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 502/814 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 214 tickets at every delay (right 92/214): 5s -256.95 · 10s -263.12 · 20s -256.66 · 30s -187.53. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 192, of which right 134/192. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5361 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5321 | 66.0% | 65.7% | +0.003 | -0.010 to +0.015 | $+142.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 5324 | 68.1% | 67.9% | +0.001 | -0.011 to +0.014 | $+70.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2623 | 44.1% | 37.9% | +0.063 | +0.046 to +0.080 | $+1644.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 998 | 63.6% | 50.6% | +0.130 | +0.101 to +0.160 | $+1300.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2092 -> **model is sharper**

## 3:30 left (5648 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5595 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+738.56 | PASSES |
| Lean (bet the side BTC is on now) | 5601 | 72.6% | 72.0% | +0.006 | -0.005 to +0.017 | $+338.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3199 | 36.9% | 32.4% | +0.045 | +0.031 to +0.060 | $+1452.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 600 | 63.0% | 51.1% | +0.119 | +0.082 to +0.157 | $+716.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1880 -> **model is sharper**

## 3:00 left (5725 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5644 | 66.2% | 63.6% | +0.026 | +0.015 to +0.036 | $+1442.16 | PASSES |
| Lean (bet the side BTC is on now) | 5652 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+260.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3587 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1401.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 207 | 84.5% | 72.3% | +0.122 | +0.073 to +0.172 | $+253.57 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1684 -> **model is sharper**

## 2:00 left (5900 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5507 | 61.8% | 59.5% | +0.023 | +0.013 to +0.032 | $+1242.66 | PASSES |
| Lean (bet the side BTC is on now) | 5420 | 82.3% | 80.2% | +0.021 | +0.011 to +0.031 | $+1141.36 | PASSES |
| Edge (model beats the ask by 3c+) | 4421 | 21.3% | 19.4% | +0.019 | +0.010 to +0.029 | $+858.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 158 | 91.8% | 72.9% | +0.189 | +0.145 to +0.233 | $+298.29 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1286 -> **model is sharper**

## 1:00 left (5842 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4355 | 49.3% | 46.4% | +0.029 | +0.020 to +0.038 | $+1272.45 | PASSES |
| Lean (bet the side BTC is on now) | 3612 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1768.64 | PASSES |
| Edge (model beats the ask by 3c+) | 5143 | 14.9% | 11.8% | +0.031 | +0.024 to +0.038 | $+1570.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0816 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6131, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6130, bias $-2.62, sd $31.79 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6915 | 3538 | 55% | 57% |
| 60%-70% | 6405 | 3871 | 65% | 70% |
| 70%-80% | 5086 | 3442 | 75% | 83% |
| 80%-90% | 10059 | 4598 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6117 | 28296 | 0.1543 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6165 (6117 with decision logging, v16+)
- Markets with a signal: 1792
- Alerts attempted: 831 · delivered: 815 · delivery failed: 16
- Simulated fills (quote available, size not verified): 214
- Expired alerts: 601 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 738 markets, would have won 506, +694.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 311 markets, would have won 250, +852.66 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 764/815 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6427 · valid comparisons: 5840
- Missing/untrusted: 123 sampling gaps (>6s hole or <20 samples), 426 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.69, typical gap $7.12, worst $359.05
- Coinbase would have named the wrong winner: 127/5840 (2.2%)
- Rounds settling within $10 of the target: 659, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1616, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2862, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 814 (goal: 300)
- Simulated paper trades: 214 · no-trade (expired/unconfirmed): 600
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/214 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -187.53 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 831
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 406/814 | 408 | 0 | +573.92 |
| 10s | 366/814 | 448 | 0 | +466.09 |
| 20s | 308/814 | 506 | 0 | +174.59 |
| 30s | 214/814 | 600 | 0 | -187.53 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 585 · loops: 965092 · loops over 5s: 59 (0.01%)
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
