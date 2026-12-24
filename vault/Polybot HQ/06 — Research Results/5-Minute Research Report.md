---
polybot_auto: true
updated: 2026-12-24 10:26 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-24 10:25 UTC | 37760 checkpoints logged | 34421 graded | 7673 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7625 settled rounds observed · 1028 alerts (1006 delivered) · **259 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7281 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 762
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7625 rounds -> model sharper
3. **Simulated profit after fees:** -329.59 on 259 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.72 to +0.17
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 259 trades at the live 0.11 coefficient -351.76 · zero fee -189.38. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 497/1006 · 10s 432/1006 · 20s 356/1006 · 30s 259/1006
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 732 runs, stalls over 5s 72/1207594 loops, longest BTC price gap 1162.7s · checks with no market quote 3226/37488 (book fallback used 12900) · bad close samples 167 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 259/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 259/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 613/1005 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 259 tickets at every delay (right 106/259): 5s -424.43 · 10s -430.83 · 20s -417.54 · 30s -329.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 238, of which right 161/238. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6283 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6237 | 66.0% | 65.3% | +0.006 | -0.005 to +0.018 | $+401.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 6246 | 67.9% | 67.5% | +0.003 | -0.008 to +0.014 | $+195.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3087 | 45.0% | 38.5% | +0.065 | +0.049 to +0.080 | $+1997.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1227 | 63.5% | 50.7% | +0.128 | +0.101 to +0.154 | $+1567.77 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (6666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6605 | 66.0% | 64.3% | +0.017 | +0.006 to +0.027 | $+1112.41 | PASSES |
| Lean (bet the side BTC is on now) | 6618 | 72.6% | 71.8% | +0.008 | -0.002 to +0.019 | $+542.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3766 | 38.1% | 33.1% | +0.050 | +0.036 to +0.063 | $+1876.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 732 | 63.0% | 50.9% | +0.121 | +0.087 to +0.155 | $+885.04 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1888 -> **model is sharper**

## 3:00 left (6825 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6733 | 66.2% | 63.6% | +0.027 | +0.017 to +0.037 | $+1808.59 | PASSES |
| Lean (bet the side BTC is on now) | 6749 | 75.7% | 75.1% | +0.007 | -0.003 to +0.017 | $+455.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4234 | 32.2% | 28.3% | +0.038 | +0.026 to +0.050 | $+1617.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 248 | 85.5% | 72.2% | +0.132 | +0.088 to +0.177 | $+328.48 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1680 -> **model is sharper**

## 2:00 left (7360 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6900 | 62.0% | 59.4% | +0.025 | +0.017 to +0.034 | $+1737.94 | PASSES |
| Lean (bet the side BTC is on now) | 6807 | 82.2% | 79.8% | +0.024 | +0.015 to +0.032 | $+1617.21 | PASSES |
| Edge (model beats the ask by 3c+) | 5489 | 22.0% | 20.0% | +0.020 | +0.012 to +0.029 | $+1121.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 211 | 91.0% | 72.5% | +0.185 | +0.146 to +0.225 | $+390.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1294 -> **model is sharper**

## 1:00 left (7287 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5488 | 50.0% | 46.9% | +0.031 | +0.022 to +0.039 | $+1676.98 | PASSES |
| Lean (bet the side BTC is on now) | 4594 | 86.7% | 81.7% | +0.050 | +0.041 to +0.060 | $+2311.32 | PASSES |
| Edge (model beats the ask by 3c+) | 6406 | 14.8% | 11.9% | +0.029 | +0.022 to +0.035 | $+1842.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7639, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7637, bias $-1.49, sd $33.85 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8408 | 4310 | 55% | 57% |
| 60%-70% | 7645 | 4681 | 65% | 71% |
| 70%-80% | 6105 | 4175 | 75% | 83% |
| 80%-90% | 12252 | 5666 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7625 | 34241 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7673 (7625 with decision logging, v16+)
- Markets with a signal: 2213
- Alerts attempted: 1028 · delivered: 1006 · delivery failed: 22
- Simulated fills (quote available, size not verified): 259
- Expired alerts: 747 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 895 markets, would have won 618, +859.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 391 markets, would have won 314, +1067.40 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 47 markets, would have won 37, +71.42 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 953/1006 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8043 · valid comparisons: 7281
- Missing/untrusted: 167 sampling gaps (>6s hole or <20 samples), 557 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.83, worst $559.71
- Coinbase would have named the wrong winner: 153/7281 (2.1%)
- Rounds settling within $10 of the target: 866, wrong winner 142 (16%)
- Rounds settling within $25 of the target: 2151, wrong winner 149 (7%)
- Rounds settling within $50 of the target: 3754, wrong winner 149 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1005 (goal: 300)
- Simulated paper trades: 259 · no-trade (expired/unconfirmed): 746
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 106/259 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -329.59 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1028
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 497/1005 | 508 | 0 | +477.42 |
| 10s | 432/1005 | 573 | 0 | +328.75 |
| 20s | 356/1005 | 649 | 0 | +0.27 |
| 30s | 259/1005 | 746 | 0 | -329.59 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 732 · loops: 1207594 · loops over 5s: 72 (0.01%)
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
