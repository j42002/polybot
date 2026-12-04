---
polybot_auto: true
updated: 2026-12-04 19:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 18:58 UTC | 12550 checkpoints logged | 12098 graded | 2560 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2512 settled rounds observed · 386 alerts (380 delivered) · **114 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2430 valid rounds (3.3%) where Coinbase points at the wrong winner · missing 162
2. **Model vs market accuracy (Brier, lower is better):** model 0.1562 vs market 0.1590 on 2512 rounds -> model sharper
3. **Simulated profit after fees:** -144.21 on 114 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.38 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 114 trades at the live 0.11 coefficient -153.96 · zero fee -82.53. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 192/380 · 10s 182/380 · 20s 158/380 · 30s 114/380
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 236 runs, stalls over 5s 20/389336 loops, longest BTC price gap 21.8s · checks with no market quote 357/12278 (book fallback used 5002) · bad close samples 50 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 114/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 114/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 224/380 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 114 tickets at every delay (right 48/114): 5s -158.95 · 10s -161.04 · 20s -150.66 · 30s -144.21. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 78, of which right 53/78. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2306 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2294 | 66.7% | 65.7% | +0.010 | -0.008 to +0.029 | $+235.03 | NO EDGE |
| Lean (bet the side BTC is on now) | 2297 | 67.7% | 67.9% | -0.002 | -0.021 to +0.017 | $-48.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1198 | 45.2% | 39.2% | +0.060 | +0.035 to +0.085 | $+718.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 500 | 61.8% | 51.1% | +0.107 | +0.065 to +0.149 | $+535.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2101 -> **model is sharper**

## 3:30 left (2444 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2423 | 65.5% | 64.4% | +0.011 | -0.006 to +0.028 | $+263.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 2429 | 72.5% | 71.9% | +0.006 | -0.011 to +0.023 | $+141.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1427 | 37.4% | 33.3% | +0.041 | +0.019 to +0.063 | $+589.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 269 | 59.1% | 50.8% | +0.083 | +0.025 to +0.141 | $+223.75 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1849 vs market 0.1883 -> **model is sharper**

## 3:00 left (2462 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2430 | 67.3% | 63.9% | +0.034 | +0.017 to +0.050 | $+815.77 | PASSES |
| Lean (bet the side BTC is on now) | 2433 | 75.9% | 75.4% | +0.005 | -0.011 to +0.021 | $+115.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1580 | 32.0% | 28.8% | +0.032 | +0.013 to +0.051 | $+504.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 110 | 86.4% | 72.1% | +0.143 | +0.077 to +0.208 | $+157.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1650 vs market 0.1667 -> **model is sharper**

## 2:00 left (2462 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2280 | 60.9% | 59.6% | +0.014 | -0.001 to +0.029 | $+312.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 2235 | 81.6% | 80.5% | +0.011 | -0.004 to +0.026 | $+246.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1863 | 20.9% | 19.5% | +0.014 | -0.001 to +0.029 | $+255.89 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 66 | 87.9% | 72.5% | +0.154 | +0.073 to +0.234 | $+101.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1300 vs market 0.1292 -> **market is sharper**

## 1:00 left (2424 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1779 | 49.1% | 46.1% | +0.031 | +0.016 to +0.045 | $+546.55 | PASSES |
| Lean (bet the side BTC is on now) | 1461 | 85.7% | 81.4% | +0.043 | +0.025 to +0.060 | $+622.24 | PASSES |
| Edge (model beats the ask by 3c+) | 2158 | 14.4% | 11.6% | +0.028 | +0.017 to +0.039 | $+603.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0856 vs market 0.0905 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2555, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2554, bias $-4.76, sd $30.87 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2871 | 1467 | 55% | 57% |
| 60%-70% | 2657 | 1597 | 65% | 70% |
| 70%-80% | 2189 | 1455 | 75% | 81% |
| 80%-90% | 4370 | 1923 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2512 | 11918 | 0.1562 | 0.159 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2560 (2512 with decision logging, v16+)
- Markets with a signal: 853
- Alerts attempted: 386 · delivered: 380 · delivery failed: 6
- Simulated fills (quote available, size not verified): 114
- Expired alerts: 266 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 339 markets, would have won 223, +208.00 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 172 markets, would have won 133, +427.60 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 345/380 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2592 · valid comparisons: 2430
- Missing/untrusted: 50 sampling gaps (>6s hole or <20 samples), 104 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.64, typical gap $5.79, worst $109.38
- Coinbase would have named the wrong winner: 81/2430 (3.3%)
- Rounds settling within $10 of the target: 291, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 723, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1247, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 380 (goal: 300)
- Simulated paper trades: 114 · no-trade (expired/unconfirmed): 266
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 48/114 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -144.21 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 386
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 71 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 192/380 | 188 | 0 | +128.81 |
| 10s | 182/380 | 198 | 0 | +104.14 |
| 20s | 158/380 | 222 | 0 | +30.04 |
| 30s | 114/380 | 266 | 0 | -144.21 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 236 · loops: 389336 · loops over 5s: 20 (0.01%)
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
