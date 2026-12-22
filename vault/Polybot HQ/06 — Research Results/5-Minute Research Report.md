---
polybot_auto: true
updated: 2026-12-22 11:49 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 11:48 UTC | 35314 checkpoints logged | 32438 graded | 7180 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7132 settled rounds observed · 960 alerts (941 delivered) · **247 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 147/6807 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 697
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1577 on 7132 rounds -> model sharper
3. **Simulated profit after fees:** -305.58 on 247 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.71 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 247 trades at the live 0.11 coefficient -326.76 · zero fee -171.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 468/941 · 10s 409/941 · 20s 343/941 · 30s 247/941
5. **Max drawdown:** -353.71
6. **Loop health and missing data:** 683 runs, stalls over 5s 66/1126763 loops, longest BTC price gap 1162.7s · checks with no market quote 2767/35042 (book fallback used 12095) · bad close samples 157 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 247/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 247/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 576/940 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 247 tickets at every delay (right 102/247): 5s -400.37 · 10s -407.41 · 20s -393.53 · 30s -305.58. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 221, of which right 150/221. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5971 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5925 | 65.9% | 65.4% | +0.005 | -0.007 to +0.017 | $+301.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 5934 | 67.9% | 67.6% | +0.003 | -0.009 to +0.015 | $+182.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2938 | 45.0% | 38.4% | +0.066 | +0.050 to +0.082 | $+1947.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1156 | 63.7% | 50.7% | +0.130 | +0.103 to +0.157 | $+1503.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6320 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6260 | 65.9% | 64.4% | +0.015 | +0.004 to +0.026 | $+943.21 | PASSES |
| Lean (bet the side BTC is on now) | 6273 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+485.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3578 | 37.7% | 32.9% | +0.048 | +0.034 to +0.062 | $+1712.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 691 | 63.0% | 51.0% | +0.120 | +0.085 to +0.155 | $+828.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1886 -> **model is sharper**

## 3:00 left (6443 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6354 | 66.1% | 63.6% | +0.025 | +0.015 to +0.035 | $+1605.99 | PASSES |
| Lean (bet the side BTC is on now) | 6370 | 75.7% | 75.1% | +0.006 | -0.004 to +0.016 | $+379.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4020 | 32.1% | 28.3% | +0.038 | +0.026 to +0.051 | $+1543.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 235 | 84.7% | 72.2% | +0.124 | +0.078 to +0.171 | $+292.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (6890 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6447 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1666.63 | PASSES |
| Lean (bet the side BTC is on now) | 6360 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1468.04 | PASSES |
| Edge (model beats the ask by 3c+) | 5149 | 22.0% | 19.9% | +0.021 | +0.012 to +0.030 | $+1070.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 200 | 91.0% | 72.5% | +0.185 | +0.144 to +0.225 | $+369.81 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1294 -> **model is sharper**

## 1:00 left (6814 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5122 | 49.6% | 46.5% | +0.031 | +0.023 to +0.039 | $+1583.93 | PASSES |
| Lean (bet the side BTC is on now) | 4277 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2145.23 | PASSES |
| Edge (model beats the ask by 3c+) | 5995 | 14.9% | 11.9% | +0.030 | +0.023 to +0.036 | $+1797.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7146, bias $-0.01, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7144, bias $-1.40, sd $34.66 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7907 | 4049 | 55% | 57% |
| 60%-70% | 7224 | 4411 | 65% | 70% |
| 70%-80% | 5779 | 3946 | 75% | 83% |
| 80%-90% | 11517 | 5310 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7132 | 32258 | 0.1539 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7180 (7132 with decision logging, v16+)
- Markets with a signal: 2085
- Alerts attempted: 960 · delivered: 941 · delivery failed: 19
- Simulated fills (quote available, size not verified): 247
- Expired alerts: 694 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 844 markets, would have won 581, +797.00 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 379 markets, would have won 304, +1028.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 889/941 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7504 · valid comparisons: 6807
- Missing/untrusted: 157 sampling gaps (>6s hole or <20 samples), 502 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $16.36, worst $559.71
- Coinbase would have named the wrong winner: 147/6807 (2.2%)
- Rounds settling within $10 of the target: 810, wrong winner 136 (17%)
- Rounds settling within $25 of the target: 1988, wrong winner 143 (7%)
- Rounds settling within $50 of the target: 3476, wrong winner 143 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 940 (goal: 300)
- Simulated paper trades: 247 · no-trade (expired/unconfirmed): 693
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/247 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -305.58 at $10 a trade · max drawdown: -353.71

## Ticket speed (measured, not assumed)

- Tickets: 960
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 468/940 | 472 | 0 | +446.34 |
| 10s | 409/940 | 531 | 0 | +320.41 |
| 20s | 343/940 | 597 | 0 | +34.85 |
| 30s | 247/940 | 693 | 0 | -305.58 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 683 · loops: 1126763 · loops over 5s: 66 (0.01%)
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
