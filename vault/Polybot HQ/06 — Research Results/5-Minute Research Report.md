---
polybot_auto: true
updated: 2026-12-27 00:15 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-26 23:21 UTC | 41095 checkpoints logged | 37245 graded | 8351 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8303 settled rounds observed · 1121 alerts (1093 delivered) · **279 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 165/7927 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 819
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8303 rounds -> model sharper
3. **Simulated profit after fees:** -296.98 on 279 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.33
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 279 trades at the live 0.11 coefficient -320.67 · zero fee -147.22. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 549/1093 · 10s 479/1093 · 20s 380/1093 · 30s 279/1093
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 796 runs, stalls over 5s 84/1313162 loops, longest BTC price gap 1162.7s · checks with no market quote 3736/40823 (book fallback used 14005) · bad close samples 179 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 279/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 279/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 672/1092 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 279 tickets at every delay (right 117/279): 5s -385.31 · 10s -391.69 · 20s -384.75 · 30s -296.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 270, of which right 184/270. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6774 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6727 | 66.1% | 65.3% | +0.007 | -0.004 to +0.018 | $+486.14 | NO EDGE |
| Lean (bet the side BTC is on now) | 6737 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+244.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3325 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2154.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1317 | 63.9% | 50.7% | +0.132 | +0.107 to +0.157 | $+1738.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2098 -> **model is sharper**

## 3:30 left (7191 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7128 | 65.9% | 64.3% | +0.017 | +0.007 to +0.027 | $+1183.55 | PASSES |
| Lean (bet the side BTC is on now) | 7143 | 72.6% | 71.8% | +0.009 | -0.001 to +0.019 | $+611.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4055 | 38.2% | 33.2% | +0.049 | +0.036 to +0.062 | $+2006.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 804 | 62.9% | 50.8% | +0.121 | +0.089 to +0.154 | $+976.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1884 -> **model is sharper**

## 3:00 left (7371 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7278 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1908.95 | PASSES |
| Lean (bet the side BTC is on now) | 7294 | 75.7% | 75.0% | +0.007 | -0.002 to +0.017 | $+533.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4538 | 32.1% | 28.3% | +0.038 | +0.026 to +0.049 | $+1705.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 262 | 85.9% | 72.2% | +0.137 | +0.094 to +0.179 | $+357.64 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (7977 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7491 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1911.71 | PASSES |
| Lean (bet the side BTC is on now) | 7387 | 82.0% | 79.8% | +0.022 | +0.014 to +0.030 | $+1625.49 | PASSES |
| Edge (model beats the ask by 3c+) | 5934 | 22.3% | 20.0% | +0.023 | +0.014 to +0.031 | $+1343.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 231 | 90.5% | 72.3% | +0.182 | +0.144 to +0.220 | $+420.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1304 -> **model is sharper**

## 1:00 left (7932 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6002 | 50.2% | 47.2% | +0.030 | +0.022 to +0.038 | $+1808.97 | PASSES |
| Lean (bet the side BTC is on now) | 5023 | 86.7% | 81.8% | +0.049 | +0.040 to +0.059 | $+2482.86 | PASSES |
| Edge (model beats the ask by 3c+) | 6974 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1892.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0832 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8317, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8315, bias $-1.45, sd $32.85 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9133 | 4675 | 55% | 57% |
| 60%-70% | 8269 | 5063 | 65% | 71% |
| 70%-80% | 6592 | 4519 | 75% | 83% |
| 80%-90% | 13240 | 6143 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8303 | 37065 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8351 (8303 with decision logging, v16+)
- Markets with a signal: 2397
- Alerts attempted: 1121 · delivered: 1093 · delivery failed: 28
- Simulated fills (quote available, size not verified): 279
- Expired alerts: 814 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 957 markets, would have won 662, +935.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 422 markets, would have won 338, +1142.86 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 8 markets, would have won 3, -11.88 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1038/1093 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8746 · valid comparisons: 7927
- Missing/untrusted: 179 sampling gaps (>6s hole or <20 samples), 602 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $15.20, worst $559.71
- Coinbase would have named the wrong winner: 165/7927 (2.1%)
- Rounds settling within $10 of the target: 974, wrong winner 154 (16%)
- Rounds settling within $25 of the target: 2383, wrong winner 161 (7%)
- Rounds settling within $50 of the target: 4141, wrong winner 161 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1092 (goal: 300)
- Simulated paper trades: 279 · no-trade (expired/unconfirmed): 813
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 117/279 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -296.98 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1121
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 549/1092 | 543 | 0 | +649.97 |
| 10s | 479/1092 | 613 | 0 | +460.74 |
| 20s | 380/1092 | 712 | 0 | +19.62 |
| 30s | 279/1092 | 813 | 0 | -296.98 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 796 · loops: 1313162 · loops over 5s: 84 (0.01%)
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
