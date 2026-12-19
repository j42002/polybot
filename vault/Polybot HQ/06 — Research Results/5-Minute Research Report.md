---
polybot_auto: true
updated: 2026-12-19 17:46 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 17:38 UTC | 31757 checkpoints logged | 29475 graded | 6457 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6409 settled rounds observed · 852 alerts (836 delivered) · **220 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 130/6120 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 625
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 6409 rounds -> model sharper
3. **Simulated profit after fees:** -198.95 on 220 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.47 to +0.66
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 220 trades at the live 0.11 coefficient -217.93 · zero fee -78.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 416/836 · 10s 374/836 · 20s 314/836 · 30s 220/836
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 614 runs, stalls over 5s 60/1012937 loops, longest BTC price gap 1162.7s · checks with no market quote 2171/31485 (book fallback used 11134) · bad close samples 142 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 220/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 220/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 513/835 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 220 tickets at every delay (right 94/220): 5s -268.97 · 10s -274.54 · 20s -268.08 · 30s -198.95. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5478 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5436 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+164.79 | NO EDGE |
| Lean (bet the side BTC is on now) | 5441 | 68.0% | 67.9% | +0.002 | -0.010 to +0.014 | $+95.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2679 | 44.2% | 38.0% | +0.062 | +0.045 to +0.079 | $+1662.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1029 | 63.6% | 50.6% | +0.130 | +0.101 to +0.158 | $+1333.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2090 -> **model is sharper**

## 3:30 left (5793 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5738 | 65.8% | 64.6% | +0.012 | +0.001 to +0.024 | $+709.66 | PASSES |
| Lean (bet the side BTC is on now) | 5746 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+401.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3279 | 37.1% | 32.5% | +0.045 | +0.031 to +0.060 | $+1487.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 621 | 63.3% | 51.0% | +0.123 | +0.086 to +0.160 | $+762.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1878 -> **model is sharper**

## 3:00 left (5891 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5807 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1439.95 | PASSES |
| Lean (bet the side BTC is on now) | 5818 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+245.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3694 | 31.7% | 27.8% | +0.038 | +0.026 to +0.051 | $+1413.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 84.1% | 72.3% | +0.118 | +0.069 to +0.168 | $+253.10 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1682 -> **model is sharper**

## 2:00 left (6188 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5776 | 61.9% | 59.5% | +0.024 | +0.015 to +0.033 | $+1400.28 | PASSES |
| Lean (bet the side BTC is on now) | 5689 | 82.4% | 80.2% | +0.022 | +0.013 to +0.031 | $+1253.49 | PASSES |
| Edge (model beats the ask by 3c+) | 4634 | 21.5% | 19.5% | +0.020 | +0.010 to +0.029 | $+913.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 171 | 91.8% | 72.8% | +0.190 | +0.148 to +0.232 | $+324.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1279 -> **model is sharper**

## 1:00 left (6125 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4568 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1334.69 | PASSES |
| Lean (bet the side BTC is on now) | 3796 | 86.8% | 81.8% | +0.050 | +0.039 to +0.060 | $+1887.77 | PASSES |
| Edge (model beats the ask by 3c+) | 5397 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1617.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6423, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6421, bias $-2.34, sd $32.03 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7114 | 3651 | 55% | 57% |
| 60%-70% | 6582 | 3992 | 65% | 70% |
| 70%-80% | 5258 | 3570 | 75% | 83% |
| 80%-90% | 10510 | 4819 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6409 | 29295 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6457 (6409 with decision logging, v16+)
- Markets with a signal: 1856
- Alerts attempted: 852 · delivered: 836 · delivery failed: 16
- Simulated fills (quote available, size not verified): 220
- Expired alerts: 616 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 769 markets, would have won 531, +754.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 328 markets, would have won 262, +885.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 33 markets, would have won 25, +44.55 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 785/836 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6745 · valid comparisons: 6120
- Missing/untrusted: 142 sampling gaps (>6s hole or <20 samples), 445 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.52, typical gap $10.02, worst $559.71
- Coinbase would have named the wrong winner: 130/6120 (2.1%)
- Rounds settling within $10 of the target: 696, wrong winner 122 (18%)
- Rounds settling within $25 of the target: 1708, wrong winner 129 (8%)
- Rounds settling within $50 of the target: 3021, wrong winner 129 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 835 (goal: 300)
- Simulated paper trades: 220 · no-trade (expired/unconfirmed): 615
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 94/220 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -198.95 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 852
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 416/835 | 419 | 0 | +559.70 |
| 10s | 374/835 | 461 | 0 | +473.33 |
| 20s | 314/835 | 521 | 0 | +163.17 |
| 30s | 220/835 | 615 | 0 | -198.95 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 614 · loops: 1012937 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
