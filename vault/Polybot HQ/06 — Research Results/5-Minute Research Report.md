---
polybot_auto: true
updated: 2026-12-03 07:02 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-03 06:54 UTC | 10614 checkpoints logged | 10259 graded | 2163 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2115 settled rounds observed · 335 alerts (329 delivered) · **104 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 75/2060 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 114
2. **Model vs market accuracy (Brier, lower is better):** model 0.1563 vs market 0.1584 on 2115 rounds -> model sharper
3. **Simulated profit after fees:** -150.13 on 104 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.65 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 104 trades at the live 0.11 coefficient -159.03 · zero fee -93.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 167/329 · 10s 157/329 · 20s 140/329 · 30s 104/329
5. **Max drawdown:** -207.79
6. **Loop health and missing data:** 198 runs, stalls over 5s 20/326636 loops, longest BTC price gap 21.8s · checks with no market quote 259/10342 (book fallback used 4256) · bad close samples 43 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 104/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 104/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 194/329 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 104 tickets at every delay (right 43/104): 5s -166.12 · 10s -168.21 · 20s -162.96 · 30s -150.13. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 63, of which right 40/63. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1984 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1981 | 67.3% | 65.9% | +0.014 | -0.006 to +0.034 | $+283.64 | NO EDGE |
| Lean (bet the side BTC is on now) | 1984 | 67.4% | 68.1% | -0.007 | -0.027 to +0.013 | $-132.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1055 | 45.1% | 39.6% | +0.055 | +0.028 to +0.082 | $+581.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 450 | 62.4% | 51.4% | +0.110 | +0.066 to +0.155 | $+495.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2087 -> **model is sharper**

## 3:30 left (2071 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2061 | 66.0% | 64.7% | +0.014 | -0.005 to +0.032 | $+283.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 2067 | 72.3% | 72.2% | +0.000 | -0.018 to +0.019 | $+6.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1224 | 36.8% | 33.2% | +0.036 | +0.012 to +0.059 | $+434.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 224 | 56.7% | 50.6% | +0.061 | -0.003 to +0.124 | $+136.25 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1861 -> **model is sharper**

## 3:00 left (2077 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2057 | 67.2% | 64.0% | +0.032 | +0.014 to +0.049 | $+648.65 | PASSES |
| Lean (bet the side BTC is on now) | 2060 | 75.8% | 75.7% | +0.001 | -0.016 to +0.019 | $+23.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1351 | 32.0% | 28.9% | +0.031 | +0.010 to +0.051 | $+412.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 86.5% | 71.9% | +0.146 | +0.080 to +0.213 | $+152.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1655 -> **model is sharper**

## 2:00 left (2079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1931 | 60.3% | 58.9% | +0.015 | -0.001 to +0.031 | $+282.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 1888 | 81.4% | 80.6% | +0.008 | -0.009 to +0.024 | $+144.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1585 | 20.8% | 19.4% | +0.013 | -0.003 to +0.029 | $+210.41 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 57 | 86.0% | 72.4% | +0.136 | +0.044 to +0.228 | $+77.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1284 -> **market is sharper**

## 1:00 left (2048 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1508 | 48.4% | 45.8% | +0.026 | +0.011 to +0.042 | $+397.63 | PASSES |
| Lean (bet the side BTC is on now) | 1236 | 84.7% | 81.3% | +0.034 | +0.015 to +0.053 | $+421.14 | PASSES |
| Edge (model beats the ask by 3c+) | 1839 | 14.0% | 11.3% | +0.027 | +0.015 to +0.039 | $+493.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0886 vs market 0.0923 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2163, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2162, bias $-5.57, sd $21.99 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2380 | 1207 | 55% | 56% |
| 60%-70% | 2216 | 1330 | 65% | 69% |
| 70%-80% | 1873 | 1236 | 75% | 81% |
| 80%-90% | 3779 | 1614 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2115 | 10079 | 0.1563 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2163 (2115 with decision logging, v16+)
- Markets with a signal: 746
- Alerts attempted: 335 · delivered: 329 · delivery failed: 6
- Simulated fills (quote available, size not verified): 104
- Expired alerts: 225 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 296 markets, would have won 192, +157.28 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 156 markets, would have won 120, +372.39 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 296/329 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2174 · valid comparisons: 2060
- Missing/untrusted: 43 sampling gaps (>6s hole or <20 samples), 71 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-4.54, typical gap $5.07, worst $23.86
- Coinbase would have named the wrong winner: 75/2060 (3.6%)
- Rounds settling within $10 of the target: 274, wrong winner 70 (26%)
- Rounds settling within $25 of the target: 682, wrong winner 75 (11%)
- Rounds settling within $50 of the target: 1167, wrong winner 75 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 329 (goal: 300)
- Simulated paper trades: 104 · no-trade (expired/unconfirmed): 225
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/104 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -150.13 at $10 a trade · max drawdown: -207.79

## Ticket speed (measured, not assumed)

- Tickets: 335
- Coinbase trade -> we received it: median 1005 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1569 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 167/329 | 162 | 0 | -3.84 |
| 10s | 157/329 | 172 | 0 | -28.51 |
| 20s | 140/329 | 189 | 0 | -61.38 |
| 30s | 104/329 | 225 | 0 | -150.13 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 198 · loops: 326636 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
