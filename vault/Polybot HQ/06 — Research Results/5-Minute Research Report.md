---
polybot_auto: true
updated: 2027-01-01 08:05 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-01 07:39 UTC | 47992 checkpoints logged | 42178 graded | 9744 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9696 settled rounds observed · 1264 alerts (1227 delivered) · **324 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 195/9262 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 956
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1569 on 9696 rounds -> model sharper
3. **Simulated profit after fees:** -364.87 on 324 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.16
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 324 trades at the live 0.11 coefficient -392.40 · zero fee -190.72. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 644/1227 · 10s 564/1227 · 20s 431/1227 · 30s 324/1227
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 930 runs, stalls over 5s 99/1534210 loops, longest BTC price gap 1162.7s · checks with no market quote 5701/47720 (book fallback used 15099) · bad close samples 201 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 324/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 324/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 745/1225 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 324 tickets at every delay (right 135/324): 5s -455.45 · 10s -465.29 · 20s -452.06 · 30s -364.87. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 319, of which right 214/319. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7458 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7410 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+452.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 7421 | 67.9% | 67.5% | +0.004 | -0.007 to +0.014 | $+275.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3650 | 45.2% | 38.7% | +0.065 | +0.050 to +0.079 | $+2366.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1463 | 63.8% | 50.7% | +0.130 | +0.106 to +0.155 | $+1908.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7982 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7917 | 65.7% | 64.1% | +0.016 | +0.006 to +0.025 | $+1256.33 | PASSES |
| Lean (bet the side BTC is on now) | 7933 | 72.5% | 71.6% | +0.008 | -0.001 to +0.018 | $+660.97 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4481 | 38.3% | 33.5% | +0.049 | +0.036 to +0.061 | $+2173.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 911 | 62.5% | 50.9% | +0.115 | +0.085 to +0.146 | $+1050.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1887 -> **model is sharper**

## 3:00 left (8233 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8132 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1977.21 | PASSES |
| Lean (bet the side BTC is on now) | 8147 | 75.7% | 74.8% | +0.008 | -0.001 to +0.017 | $+678.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5076 | 32.4% | 28.6% | +0.038 | +0.027 to +0.049 | $+1944.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 292 | 85.6% | 72.2% | +0.134 | +0.094 to +0.175 | $+392.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1686 -> **model is sharper**

## 2:00 left (9236 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8664 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2142.42 | PASSES |
| Lean (bet the side BTC is on now) | 8540 | 81.6% | 79.6% | +0.020 | +0.012 to +0.028 | $+1719.40 | PASSES |
| Edge (model beats the ask by 3c+) | 6898 | 22.5% | 20.2% | +0.024 | +0.016 to +0.032 | $+1635.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 276 | 90.2% | 72.2% | +0.180 | +0.145 to +0.216 | $+497.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1310 -> **model is sharper**

## 1:00 left (9269 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7019 | 50.4% | 47.3% | +0.031 | +0.024 to +0.039 | $+2199.57 | PASSES |
| Lean (bet the side BTC is on now) | 5891 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+3017.72 | PASSES |
| Edge (model beats the ask by 3c+) | 8168 | 14.8% | 12.0% | +0.028 | +0.022 to +0.033 | $+2257.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0845 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9710, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9708, bias $-1.44, sd $31.04 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10262 | 5298 | 55% | 57% |
| 60%-70% | 9293 | 5711 | 65% | 71% |
| 70%-80% | 7487 | 5170 | 75% | 83% |
| 80%-90% | 15125 | 7114 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9696 | 41998 | 0.1534 | 0.1569 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9744 (9696 with decision logging, v16+)
- Markets with a signal: 2697
- Alerts attempted: 1264 · delivered: 1227 · delivery failed: 37
- Simulated fills (quote available, size not verified): 324
- Expired alerts: 903 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1084 markets, would have won 754, +1076.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 464 markets, would have won 372, +1254.95 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1169/1227 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10218 · valid comparisons: 9262
- Missing/untrusted: 201 sampling gaps (>6s hole or <20 samples), 717 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.70, typical gap $14.17, worst $559.71
- Coinbase would have named the wrong winner: 195/9262 (2.1%)
- Rounds settling within $10 of the target: 1220, wrong winner 180 (15%)
- Rounds settling within $25 of the target: 2905, wrong winner 191 (7%)
- Rounds settling within $50 of the target: 4991, wrong winner 191 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1225 (goal: 300)
- Simulated paper trades: 324 · no-trade (expired/unconfirmed): 901
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 135/324 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -364.87 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1264
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 643/1225 | 582 | 0 | +673.93 |
| 10s | 564/1225 | 661 | 0 | +483.27 |
| 20s | 431/1225 | 794 | 0 | -4.56 |
| 30s | 324/1225 | 901 | 0 | -364.87 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 930 · loops: 1534210 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
