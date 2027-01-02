# polybot report

Updated 2027-01-02 11:15 UTC | 49507 checkpoints logged | 43280 graded | 10048 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 10000 settled rounds observed · 1291 alerts (1253 delivered) · **331 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 200/9555 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 981
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1566 on 10000 rounds -> model sharper
3. **Simulated profit after fees:** -318.93 on 331 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.24 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 331 trades at the live 0.11 coefficient -347.09 · zero fee -140.87. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 659/1253 · 10s 576/1253 · 20s 438/1253 · 30s 331/1253
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 959 runs, stalls over 5s 100/1582056 loops, longest BTC price gap 1162.7s · checks with no market quote 6116/49235 (book fallback used 15351) · bad close samples 206 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 331/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 331/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 764/1252 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 331 tickets at every delay (right 140/331): 5s -402.36 · 10s -412.20 · 20s -404.69 · 30s -318.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 328, of which right 220/328. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7618 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7570 | 66.0% | 65.3% | +0.007 | -0.003 to +0.017 | $+517.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 7581 | 68.1% | 67.5% | +0.005 | -0.005 to +0.015 | $+395.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3730 | 45.0% | 38.6% | +0.064 | +0.050 to +0.078 | $+2384.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1487 | 63.8% | 50.8% | +0.131 | +0.107 to +0.155 | $+1942.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2092 -> **model is sharper**

## 3:30 left (8164 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8099 | 65.8% | 64.2% | +0.016 | +0.006 to +0.025 | $+1281.23 | PASSES |
| Lean (bet the side BTC is on now) | 8115 | 72.6% | 71.7% | +0.009 | -0.000 to +0.018 | $+729.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4591 | 38.1% | 33.3% | +0.048 | +0.036 to +0.060 | $+2201.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 925 | 62.7% | 50.9% | +0.118 | +0.088 to +0.149 | $+1093.76 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1886 -> **model is sharper**

## 3:00 left (8429 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8328 | 65.8% | 63.5% | +0.023 | +0.014 to +0.032 | $+1934.97 | PASSES |
| Lean (bet the side BTC is on now) | 8343 | 75.7% | 74.9% | +0.008 | -0.000 to +0.017 | $+706.52 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5205 | 32.2% | 28.5% | +0.038 | +0.027 to +0.048 | $+1960.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1684 -> **model is sharper**

## 2:00 left (9507 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8919 | 61.6% | 59.2% | +0.024 | +0.017 to +0.032 | $+2150.16 | PASSES |
| Lean (bet the side BTC is on now) | 8793 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1721.86 | PASSES |
| Edge (model beats the ask by 3c+) | 7136 | 22.5% | 20.2% | +0.023 | +0.016 to +0.031 | $+1662.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 283 | 90.1% | 72.1% | +0.180 | +0.144 to +0.215 | $+508.18 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1311 vs market 0.1313 -> **model is sharper**

## 1:00 left (9562 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7244 | 50.5% | 47.3% | +0.031 | +0.024 to +0.039 | $+2280.28 | PASSES |
| Lean (bet the side BTC is on now) | 6082 | 86.4% | 81.3% | +0.051 | +0.042 to +0.059 | $+3087.61 | PASSES |
| Edge (model beats the ask by 3c+) | 8440 | 14.8% | 12.0% | +0.027 | +0.022 to +0.033 | $+2281.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0849 vs market 0.0900 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=10014, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=10012, bias $-1.52, sd $30.81 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10530 | 5442 | 55% | 57% |
| 60%-70% | 9531 | 5862 | 65% | 71% |
| 70%-80% | 7707 | 5314 | 75% | 83% |
| 80%-90% | 15501 | 7321 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 10000 | 43100 | 0.1533 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 10048 (10000 with decision logging, v16+)
- Markets with a signal: 2742
- Alerts attempted: 1291 · delivered: 1253 · delivery failed: 38
- Simulated fills (quote available, size not verified): 331
- Expired alerts: 922 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1092 markets, would have won 761, +1094.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 472 markets, would have won 377, +1263.68 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1195/1253 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10536 · valid comparisons: 9555
- Missing/untrusted: 206 sampling gaps (>6s hole or <20 samples), 737 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $13.96, worst $559.71
- Coinbase would have named the wrong winner: 200/9555 (2.1%)
- Rounds settling within $10 of the target: 1271, wrong winner 185 (15%)
- Rounds settling within $25 of the target: 3030, wrong winner 196 (6%)
- Rounds settling within $50 of the target: 5200, wrong winner 196 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1252 (goal: 300)
- Simulated paper trades: 331 · no-trade (expired/unconfirmed): 921
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 140/331 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -318.93 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1291
- Coinbase trade -> we received it: median 1013 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 659/1252 | 593 | 0 | +751.69 |
| 10s | 576/1252 | 676 | 0 | +544.47 |
| 20s | 438/1252 | 814 | 0 | +42.81 |
| 30s | 331/1252 | 921 | 0 | -318.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 959 · loops: 1582056 · loops over 5s: 100 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
