# polybot report

Updated 2026-12-03 16:23 UTC | 11136 checkpoints logged | 10760 graded | 2270 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2222 settled rounds observed · 347 alerts (341 delivered) · **105 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2154 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 130
2. **Model vs market accuracy (Brier, lower is better):** model 0.1565 vs market 0.1586 on 2222 rounds -> model sharper
3. **Simulated profit after fees:** -160.66 on 105 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.73 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 105 trades at the live 0.11 coefficient -169.65 · zero fee -103.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 175/341 · 10s 165/341 · 20s 146/341 · 30s 105/341
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 208 runs, stalls over 5s 20/343136 loops, longest BTC price gap 21.8s · checks with no market quote 281/10864 (book fallback used 4488) · bad close samples 44 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 105/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 105/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 201/340 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 105 tickets at every delay (right 43/105): 5s -176.69 · 10s -178.78 · 20s -173.53 · 30s -160.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 70, of which right 45/70. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2072 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2060 | 66.9% | 65.8% | +0.011 | -0.009 to +0.031 | $+231.28 | NO EDGE |
| Lean (bet the side BTC is on now) | 2063 | 67.5% | 68.1% | -0.006 | -0.026 to +0.014 | $-120.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1092 | 45.4% | 39.4% | +0.060 | +0.034 to +0.087 | $+658.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 464 | 62.7% | 51.3% | +0.114 | +0.071 to +0.158 | $+530.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2100 -> **model is sharper**

## 3:30 left (2174 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2153 | 66.0% | 64.6% | +0.014 | -0.004 to +0.032 | $+301.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 2159 | 72.5% | 72.1% | +0.004 | -0.014 to +0.022 | $+91.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1279 | 36.5% | 33.2% | +0.033 | +0.010 to +0.057 | $+424.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 237 | 57.0% | 50.7% | +0.062 | +0.000 to +0.125 | $+147.98 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1848 vs market 0.1867 -> **model is sharper**

## 3:00 left (2182 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2150 | 67.1% | 64.0% | +0.031 | +0.013 to +0.048 | $+656.62 | PASSES |
| Lean (bet the side BTC is on now) | 2153 | 75.9% | 75.7% | +0.002 | -0.015 to +0.020 | $+50.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1418 | 31.9% | 28.9% | +0.030 | +0.010 to +0.050 | $+424.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1655 -> **model is sharper**

## 2:00 left (2183 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2021 | 60.6% | 59.2% | +0.014 | -0.002 to +0.030 | $+288.35 | NO EDGE |
| Lean (bet the side BTC is on now) | 1978 | 81.3% | 80.7% | +0.007 | -0.009 to +0.023 | $+135.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1654 | 20.8% | 19.3% | +0.015 | -0.001 to +0.031 | $+244.48 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 86.4% | 72.7% | +0.137 | +0.048 to +0.226 | $+80.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1297 vs market 0.1289 -> **market is sharper**

## 1:00 left (2149 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1569 | 48.8% | 46.1% | +0.027 | +0.012 to +0.043 | $+426.46 | PASSES |
| Lean (bet the side BTC is on now) | 1290 | 85.0% | 81.5% | +0.034 | +0.016 to +0.053 | $+442.00 | PASSES |
| Edge (model beats the ask by 3c+) | 1919 | 13.9% | 11.3% | +0.026 | +0.014 to +0.037 | $+492.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0877 vs market 0.0911 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2265, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2264, bias $-5.24, sd $27.32 (set BASIS_SD near 27)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2519 | 1278 | 55% | 56% |
| 60%-70% | 2337 | 1408 | 65% | 70% |
| 70%-80% | 1964 | 1296 | 75% | 80% |
| 80%-90% | 3929 | 1698 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2222 | 10580 | 0.1565 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2270 (2222 with decision logging, v16+)
- Markets with a signal: 775
- Alerts attempted: 347 · delivered: 341 · delivery failed: 6
- Simulated fills (quote available, size not verified): 105
- Expired alerts: 236 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 309 markets, would have won 200, +158.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 162 markets, would have won 125, +396.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 308/341 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2284 · valid comparisons: 2154
- Missing/untrusted: 44 sampling gaps (>6s hole or <20 samples), 78 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.75, typical gap $5.84, worst $109.38
- Coinbase would have named the wrong winner: 77/2154 (3.6%)
- Rounds settling within $10 of the target: 277, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 690, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1183, wrong winner 77 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 340 (goal: 300)
- Simulated paper trades: 105 · no-trade (expired/unconfirmed): 235
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/105 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -160.66 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 347
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 175/340 | 165 | 0 | +27.18 |
| 10s | 165/340 | 175 | 0 | +2.51 |
| 20s | 146/340 | 194 | 0 | -30.68 |
| 30s | 105/340 | 235 | 0 | -160.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 208 · loops: 343136 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
