---
polybot_auto: true
updated: 2026-12-23 06:47 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 05:53 UTC | 36303 checkpoints logged | 33142 graded | 7378 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7330 settled rounds observed · 979 alerts (960 delivered) · **250 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/6998 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 715
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7330 rounds -> model sharper
3. **Simulated profit after fees:** -303.75 on 250 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.69 to +0.26
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 250 trades at the live 0.11 coefficient -325.18 · zero fee -168.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 478/960 · 10s 415/960 · 20s 346/960 · 30s 250/960
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 702 runs, stalls over 5s 67/1158111 loops, longest BTC price gap 1162.7s · checks with no market quote 3051/36031 (book fallback used 12257) · bad close samples 161 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 250/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 250/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 588/959 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 250 tickets at every delay (right 103/250): 5s -404.77 · 10s -411.81 · 20s -391.70 · 30s -303.75. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 228, of which right 155/228. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6061 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6015 | 66.0% | 65.4% | +0.006 | -0.006 to +0.017 | $+337.47 | NO EDGE |
| Lean (bet the side BTC is on now) | 6024 | 68.0% | 67.6% | +0.004 | -0.008 to +0.015 | $+226.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2980 | 45.1% | 38.4% | +0.066 | +0.050 to +0.082 | $+1973.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1178 | 63.8% | 50.7% | +0.131 | +0.104 to +0.157 | $+1538.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2095 -> **model is sharper**

## 3:30 left (6428 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6367 | 65.9% | 64.4% | +0.015 | +0.005 to +0.026 | $+977.26 | PASSES |
| Lean (bet the side BTC is on now) | 6380 | 72.6% | 71.8% | +0.008 | -0.003 to +0.019 | $+508.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3640 | 37.8% | 33.0% | +0.049 | +0.035 to +0.062 | $+1766.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 701 | 62.8% | 51.0% | +0.118 | +0.083 to +0.153 | $+826.09 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1884 -> **model is sharper**

## 3:00 left (6565 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6475 | 66.1% | 63.6% | +0.025 | +0.016 to +0.035 | $+1646.01 | PASSES |
| Lean (bet the side BTC is on now) | 6491 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+429.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4085 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1567.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 240 | 85.0% | 72.3% | +0.127 | +0.081 to +0.172 | $+304.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1680 -> **model is sharper**

## 2:00 left (7082 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6632 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1730.13 | PASSES |
| Lean (bet the side BTC is on now) | 6542 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1514.93 | PASSES |
| Edge (model beats the ask by 3c+) | 5294 | 22.0% | 20.0% | +0.021 | +0.012 to +0.030 | $+1107.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 206 | 91.3% | 72.5% | +0.188 | +0.148 to +0.227 | $+386.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1296 -> **model is sharper**

## 1:00 left (7006 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5265 | 49.9% | 46.8% | +0.031 | +0.023 to +0.040 | $+1650.58 | PASSES |
| Lean (bet the side BTC is on now) | 4402 | 86.6% | 81.6% | +0.051 | +0.041 to +0.060 | $+2223.60 | PASSES |
| Edge (model beats the ask by 3c+) | 6153 | 14.9% | 11.9% | +0.030 | +0.023 to +0.036 | $+1833.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7344, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7342, bias $-1.44, sd $34.39 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8062 | 4135 | 55% | 57% |
| 60%-70% | 7363 | 4502 | 65% | 71% |
| 70%-80% | 5889 | 4028 | 75% | 83% |
| 80%-90% | 11817 | 5462 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7330 | 32962 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7378 (7330 with decision logging, v16+)
- Markets with a signal: 2127
- Alerts attempted: 979 · delivered: 960 · delivery failed: 19
- Simulated fills (quote available, size not verified): 250
- Expired alerts: 710 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 865 markets, would have won 597, +823.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 380 markets, would have won 305, +1034.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 45 markets, would have won 35, +65.05 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 908/960 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7713 · valid comparisons: 6998
- Missing/untrusted: 161 sampling gaps (>6s hole or <20 samples), 516 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.76, typical gap $16.14, worst $559.71
- Coinbase would have named the wrong winner: 149/6998 (2.1%)
- Rounds settling within $10 of the target: 836, wrong winner 138 (17%)
- Rounds settling within $25 of the target: 2038, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3568, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 959 (goal: 300)
- Simulated paper trades: 250 · no-trade (expired/unconfirmed): 709
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 103/250 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -303.75 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 979
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 478/959 | 481 | 0 | +466.62 |
| 10s | 415/959 | 544 | 0 | +319.47 |
| 20s | 346/959 | 613 | 0 | +36.68 |
| 30s | 250/959 | 709 | 0 | -303.75 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 702 · loops: 1158111 · loops over 5s: 67 (0.01%)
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
