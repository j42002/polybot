---
polybot_auto: true
updated: 2026-12-22 04:12 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 04:12 UTC | 34896 checkpoints logged | 32086 graded | 7095 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7047 settled rounds observed · 945 alerts (926 delivered) · **243 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6726 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 690
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 7047 rounds -> model sharper
3. **Simulated profit after fees:** -280.60 on 243 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.65 to +0.34
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 243 trades at the live 0.11 coefficient -301.43 · zero fee -148.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 459/926 · 10s 404/926 · 20s 339/926 · 30s 243/926
5. **Max drawdown:** -330.94
6. **Loop health and missing data:** 675 runs, stalls over 5s 66/1113564 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34624 (book fallback used 11965) · bad close samples 155 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 243/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 243/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 566/925 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 243 tickets at every delay (right 101/243): 5s -376.81 · 10s -382.43 · 20s -368.55 · 30s -280.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 216, of which right 145/216. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5913 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5867 | 65.9% | 65.4% | +0.005 | -0.007 to +0.017 | $+301.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 5876 | 67.9% | 67.6% | +0.003 | -0.009 to +0.015 | $+175.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2910 | 44.8% | 38.3% | +0.065 | +0.049 to +0.081 | $+1892.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1138 | 63.4% | 50.6% | +0.128 | +0.101 to +0.156 | $+1459.51 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2096 -> **model is sharper**

## 3:30 left (6257 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6197 | 65.8% | 64.4% | +0.014 | +0.003 to +0.025 | $+868.35 | PASSES |
| Lean (bet the side BTC is on now) | 6210 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+474.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3544 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1658.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 685 | 62.9% | 51.0% | +0.119 | +0.084 to +0.155 | $+818.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1884 -> **model is sharper**

## 3:00 left (6377 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6289 | 66.1% | 63.6% | +0.024 | +0.014 to +0.034 | $+1534.08 | PASSES |
| Lean (bet the side BTC is on now) | 6304 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+380.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3984 | 31.9% | 28.2% | +0.037 | +0.025 to +0.050 | $+1490.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 227 | 84.1% | 72.3% | +0.119 | +0.071 to +0.167 | $+269.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (6807 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6367 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1651.23 | PASSES |
| Lean (bet the side BTC is on now) | 6282 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1431.89 | PASSES |
| Edge (model beats the ask by 3c+) | 5087 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1023.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1293 -> **model is sharper**

## 1:00 left (6732 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5056 | 49.7% | 46.6% | +0.031 | +0.023 to +0.040 | $+1584.00 | PASSES |
| Lean (bet the side BTC is on now) | 4221 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2114.10 | PASSES |
| Edge (model beats the ask by 3c+) | 5920 | 14.9% | 11.9% | +0.031 | +0.024 to +0.037 | $+1816.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7061, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=7059, bias $-1.44, sd $34.82 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7827 | 4006 | 55% | 57% |
| 60%-70% | 7147 | 4358 | 65% | 70% |
| 70%-80% | 5703 | 3893 | 75% | 83% |
| 80%-90% | 11398 | 5254 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7047 | 31906 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7095 (7047 with decision logging, v16+)
- Markets with a signal: 2057
- Alerts attempted: 945 · delivered: 926 · delivery failed: 19
- Simulated fills (quote available, size not verified): 243
- Expired alerts: 683 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 834 markets, would have won 572, +774.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 374 markets, would have won 299, +1003.77 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 41 markets, would have won 31, +51.61 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 874/926 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7416 · valid comparisons: 6726
- Missing/untrusted: 155 sampling gaps (>6s hole or <20 samples), 497 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $16.46, worst $559.71
- Coinbase would have named the wrong winner: 146/6726 (2.2%)
- Rounds settling within $10 of the target: 798, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1960, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3425, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 925 (goal: 300)
- Simulated paper trades: 243 · no-trade (expired/unconfirmed): 682
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 101/243 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -280.60 at $10 a trade · max drawdown: -330.94

## Ticket speed (measured, not assumed)

- Tickets: 945
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 459/925 | 466 | 0 | +430.22 |
| 10s | 404/925 | 521 | 0 | +334.62 |
| 20s | 339/925 | 586 | 0 | +59.83 |
| 30s | 243/925 | 682 | 0 | -280.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 675 · loops: 1113564 · loops over 5s: 66 (0.01%)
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
