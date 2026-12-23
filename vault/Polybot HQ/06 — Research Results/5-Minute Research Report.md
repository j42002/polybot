---
polybot_auto: true
updated: 2026-12-23 03:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 03:58 UTC | 36198 checkpoints logged | 33053 graded | 7356 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7308 settled rounds observed · 978 alerts (959 delivered) · **249 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/6978 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 713
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7308 rounds -> model sharper
3. **Simulated profit after fees:** -326.42 on 249 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.78 to +0.16
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 249 trades at the live 0.11 coefficient -347.74 · zero fee -191.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 477/959 · 10s 414/959 · 20s 345/959 · 30s 249/959
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 700 runs, stalls over 5s 67/1154811 loops, longest BTC price gap 1162.7s · checks with no market quote 3033/35926 (book fallback used 12231) · bad close samples 160 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 249/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 249/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 587/958 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 249 tickets at every delay (right 102/249): 5s -421.20 · 10s -428.24 · 20s -414.37 · 30s -326.42. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 228, of which right 155/228. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6046 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6000 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+312.11 | NO EDGE |
| Lean (bet the side BTC is on now) | 6009 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+208.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2974 | 45.1% | 38.5% | +0.066 | +0.050 to +0.082 | $+1964.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1175 | 63.7% | 50.7% | +0.130 | +0.103 to +0.157 | $+1531.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6411 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6350 | 65.8% | 64.4% | +0.015 | +0.004 to +0.026 | $+946.77 | PASSES |
| Lean (bet the side BTC is on now) | 6363 | 72.6% | 71.8% | +0.008 | -0.003 to +0.019 | $+514.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3633 | 37.8% | 33.0% | +0.048 | +0.034 to +0.062 | $+1744.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 701 | 62.8% | 51.0% | +0.118 | +0.083 to +0.153 | $+826.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1884 -> **model is sharper**

## 3:00 left (6547 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6457 | 66.1% | 63.6% | +0.025 | +0.015 to +0.035 | $+1641.02 | PASSES |
| Lean (bet the side BTC is on now) | 6473 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+431.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4078 | 32.1% | 28.3% | +0.039 | +0.027 to +0.051 | $+1574.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 239 | 84.9% | 72.3% | +0.127 | +0.081 to +0.172 | $+302.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7064 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6616 | 62.1% | 59.5% | +0.026 | +0.018 to +0.035 | $+1739.88 | PASSES |
| Lean (bet the side BTC is on now) | 6526 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1523.64 | PASSES |
| Edge (model beats the ask by 3c+) | 5280 | 22.0% | 19.9% | +0.020 | +0.011 to +0.029 | $+1080.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 205 | 91.2% | 72.5% | +0.187 | +0.148 to +0.227 | $+384.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1294 -> **model is sharper**

## 1:00 left (6985 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5251 | 49.9% | 46.7% | +0.031 | +0.023 to +0.040 | $+1651.74 | PASSES |
| Lean (bet the side BTC is on now) | 4390 | 86.7% | 81.6% | +0.051 | +0.041 to +0.060 | $+2218.21 | PASSES |
| Edge (model beats the ask by 3c+) | 6137 | 14.9% | 11.9% | +0.030 | +0.023 to +0.036 | $+1835.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7322, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7320, bias $-1.43, sd $34.43 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8046 | 4124 | 55% | 57% |
| 60%-70% | 7340 | 4489 | 65% | 71% |
| 70%-80% | 5875 | 4016 | 75% | 83% |
| 80%-90% | 11781 | 5445 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7308 | 32873 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7356 (7308 with decision logging, v16+)
- Markets with a signal: 2122
- Alerts attempted: 978 · delivered: 959 · delivery failed: 19
- Simulated fills (quote available, size not verified): 249
- Expired alerts: 710 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 862 markets, would have won 595, +823.41 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 380 markets, would have won 305, +1034.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 907/959 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7691 · valid comparisons: 6978
- Missing/untrusted: 160 sampling gaps (>6s hole or <20 samples), 515 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.76, typical gap $16.16, worst $559.71
- Coinbase would have named the wrong winner: 149/6978 (2.1%)
- Rounds settling within $10 of the target: 832, wrong winner 138 (17%)
- Rounds settling within $25 of the target: 2032, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3557, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 958 (goal: 300)
- Simulated paper trades: 249 · no-trade (expired/unconfirmed): 709
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/249 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -326.42 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 978
- Coinbase trade -> we received it: median 1000 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 477/958 | 481 | 0 | +450.19 |
| 10s | 414/958 | 544 | 0 | +303.04 |
| 20s | 345/958 | 613 | 0 | +14.01 |
| 30s | 249/958 | 709 | 0 | -326.42 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 700 · loops: 1154811 · loops over 5s: 67 (0.01%)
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
