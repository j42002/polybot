---
polybot_auto: true
updated: 2026-12-24 20:24 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-24 19:56 UTC | 38278 checkpoints logged | 34887 graded | 7777 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7729 settled rounds observed · 1051 alerts (1027 delivered) · **264 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7381 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 772
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7729 rounds -> model sharper
3. **Simulated profit after fees:** -282.79 on 264 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.51 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 264 trades at the live 0.11 coefficient -305.40 · zero fee -139.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 509/1027 · 10s 444/1027 · 20s 361/1027 · 30s 264/1027
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 742 runs, stalls over 5s 78/1224080 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38006 (book fallback used 13107) · bad close samples 168 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 264/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 264/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 631/1026 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 264 tickets at every delay (right 110/264): 5s -374.22 · 10s -380.62 · 20s -370.74 · 30s -282.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 245, of which right 167/245. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6367 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6321 | 66.0% | 65.4% | +0.006 | -0.005 to +0.017 | $+388.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 6330 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+207.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3134 | 44.9% | 38.4% | +0.065 | +0.049 to +0.081 | $+2034.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1246 | 63.7% | 50.7% | +0.131 | +0.104 to +0.157 | $+1627.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (6758 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6697 | 65.9% | 64.2% | +0.017 | +0.006 to +0.027 | $+1120.61 | PASSES |
| Lean (bet the side BTC is on now) | 6710 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+537.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3823 | 38.2% | 33.1% | +0.051 | +0.038 to +0.065 | $+1958.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 745 | 63.4% | 50.8% | +0.125 | +0.092 to +0.159 | $+932.80 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1887 -> **model is sharper**

## 3:00 left (6920 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6828 | 66.2% | 63.6% | +0.027 | +0.017 to +0.036 | $+1823.02 | PASSES |
| Lean (bet the side BTC is on now) | 6844 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+483.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4290 | 32.1% | 28.3% | +0.038 | +0.027 to +0.050 | $+1645.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 250 | 85.6% | 72.2% | +0.134 | +0.090 to +0.178 | $+335.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1679 -> **model is sharper**

## 2:00 left (7458 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6991 | 62.1% | 59.5% | +0.026 | +0.017 to +0.034 | $+1807.29 | PASSES |
| Lean (bet the side BTC is on now) | 6895 | 82.3% | 79.9% | +0.024 | +0.015 to +0.033 | $+1658.85 | PASSES |
| Edge (model beats the ask by 3c+) | 5559 | 22.1% | 20.0% | +0.021 | +0.012 to +0.030 | $+1169.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1287 vs market 0.1293 -> **model is sharper**

## 1:00 left (7384 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5557 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1675.68 | PASSES |
| Lean (bet the side BTC is on now) | 4647 | 86.7% | 81.7% | +0.050 | +0.041 to +0.060 | $+2324.88 | PASSES |
| Edge (model beats the ask by 3c+) | 6496 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1878.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7743, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7741, bias $-1.48, sd $33.75 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8516 | 4363 | 55% | 57% |
| 60%-70% | 7741 | 4740 | 65% | 71% |
| 70%-80% | 6177 | 4226 | 75% | 83% |
| 80%-90% | 12442 | 5747 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7729 | 34707 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7777 (7729 with decision logging, v16+)
- Markets with a signal: 2247
- Alerts attempted: 1051 · delivered: 1027 · delivery failed: 24
- Simulated fills (quote available, size not verified): 264
- Expired alerts: 763 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 901 markets, would have won 623, +874.29 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 397 markets, would have won 319, +1089.22 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 48 markets, would have won 38, +74.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 974/1027 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8153 · valid comparisons: 7381
- Missing/untrusted: 168 sampling gaps (>6s hole or <20 samples), 566 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.73, worst $559.71
- Coinbase would have named the wrong winner: 154/7381 (2.1%)
- Rounds settling within $10 of the target: 873, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2173, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3798, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1026 (goal: 300)
- Simulated paper trades: 264 · no-trade (expired/unconfirmed): 762
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 110/264 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -282.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1051
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 509/1026 | 517 | 0 | +591.68 |
| 10s | 444/1026 | 582 | 0 | +443.01 |
| 20s | 361/1026 | 665 | 0 | +47.07 |
| 30s | 264/1026 | 762 | 0 | -282.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 742 · loops: 1224080 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
