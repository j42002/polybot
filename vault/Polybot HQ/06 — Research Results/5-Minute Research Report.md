---
polybot_auto: true
updated: 2026-12-11 16:19 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-11 15:59 UTC | 21475 checkpoints logged | 20415 graded | 4365 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4317 settled rounds observed · 649 alerts (640 delivered) · **162 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4127 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 377
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 4317 rounds -> model sharper
3. **Simulated profit after fees:** -164.66 on 162 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.82 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 162 trades at the live 0.11 coefficient -178.59 · zero fee -76.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 284/640 · 10s 263/640 · 20s 225/640 · 30s 162/640
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 410 runs, stalls over 5s 37/676397 loops, longest BTC price gap 21.8s · checks with no market quote 950/21203 (book fallback used 7931) · bad close samples 87 · undelivered alerts 9 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 162/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 162/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 392/639 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 162 tickets at every delay (right 69/162): 5s -200.27 · 10s -208.06 · 20s -198.73 · 30s -164.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 122, of which right 86/122. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3861 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3821 | 65.9% | 65.4% | +0.005 | -0.009 to +0.020 | $+195.05 | NO EDGE |
| Lean (bet the side BTC is on now) | 3824 | 68.0% | 67.7% | +0.003 | -0.011 to +0.018 | $+115.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1945 | 45.1% | 38.2% | +0.069 | +0.050 to +0.089 | $+1349.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 768 | 63.4% | 50.6% | +0.128 | +0.095 to +0.162 | $+985.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2111 -> **model is sharper**

## 3:30 left (4098 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4046 | 66.4% | 64.3% | +0.021 | +0.008 to +0.034 | $+858.12 | PASSES |
| Lean (bet the side BTC is on now) | 4052 | 72.9% | 71.7% | +0.012 | -0.002 to +0.025 | $+468.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2354 | 38.1% | 32.9% | +0.052 | +0.035 to +0.069 | $+1228.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 463 | 63.3% | 51.5% | +0.118 | +0.076 to +0.160 | $+546.29 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1874 -> **model is sharper**

## 3:00 left (4143 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4070 | 67.0% | 63.6% | +0.034 | +0.022 to +0.047 | $+1387.72 | PASSES |
| Lean (bet the side BTC is on now) | 4074 | 76.1% | 75.4% | +0.008 | -0.005 to +0.020 | $+318.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2620 | 32.1% | 28.1% | +0.040 | +0.025 to +0.055 | $+1039.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 157 | 87.3% | 72.4% | +0.149 | +0.096 to +0.202 | $+233.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1671 -> **model is sharper**

## 2:00 left (4177 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3861 | 61.8% | 59.4% | +0.023 | +0.012 to +0.034 | $+897.58 | PASSES |
| Lean (bet the side BTC is on now) | 3790 | 82.6% | 80.3% | +0.023 | +0.011 to +0.034 | $+862.23 | PASSES |
| Edge (model beats the ask by 3c+) | 3131 | 20.6% | 19.1% | +0.015 | +0.004 to +0.026 | $+467.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 90.1% | 73.0% | +0.171 | +0.112 to +0.230 | $+172.55 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1259 -> **market is sharper**

## 1:00 left (4136 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3043 | 49.1% | 45.8% | +0.033 | +0.022 to +0.044 | $+1000.30 | PASSES |
| Lean (bet the side BTC is on now) | 2488 | 86.9% | 81.3% | +0.056 | +0.043 to +0.069 | $+1383.01 | PASSES |
| Edge (model beats the ask by 3c+) | 3648 | 14.4% | 11.7% | +0.028 | +0.020 to +0.036 | $+1014.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0799 vs market 0.0871 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4331, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4330, bias $-3.85, sd $35.44 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5000 | 2542 | 55% | 57% |
| 60%-70% | 4509 | 2735 | 65% | 71% |
| 70%-80% | 3654 | 2455 | 75% | 83% |
| 80%-90% | 7241 | 3262 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4317 | 20235 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4365 (4317 with decision logging, v16+)
- Markets with a signal: 1357
- Alerts attempted: 649 · delivered: 640 · delivery failed: 9
- Simulated fills (quote available, size not verified): 162
- Expired alerts: 478 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 531 markets, would have won 363, +490.06 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 245 markets, would have won 196, +674.35 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 593/640 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4504 · valid comparisons: 4127
- Missing/untrusted: 87 sampling gaps (>6s hole or <20 samples), 252 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.79, typical gap $7.96, worst $359.05
- Coinbase would have named the wrong winner: 97/4127 (2.4%)
- Rounds settling within $10 of the target: 421, wrong winner 91 (22%)
- Rounds settling within $25 of the target: 1053, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1884, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 639 (goal: 300)
- Simulated paper trades: 162 · no-trade (expired/unconfirmed): 477
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 69/162 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -164.66 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 649
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 284/639 | 355 | 0 | +312.92 |
| 10s | 263/639 | 376 | 0 | +261.70 |
| 20s | 225/639 | 414 | 0 | +68.11 |
| 30s | 162/639 | 477 | 0 | -164.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 410 · loops: 676397 · loops over 5s: 37 (0.01%)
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
