---
polybot_auto: true
updated: 2026-12-04 01:30 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-04 00:55 UTC | 11609 checkpoints logged | 11211 graded | 2367 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2319 settled rounds observed · 355 alerts (349 delivered) · **107 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2246 valid rounds (3.4%) where Coinbase points at the wrong winner · missing 137
2. **Model vs market accuracy (Brier, lower is better):** model 0.1573 vs market 0.1598 on 2319 rounds -> model sharper
3. **Simulated profit after fees:** -151.63 on 107 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.61 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 107 trades at the live 0.11 coefficient -160.82 · zero fee -93.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 178/349 · 10s 168/349 · 20s 148/349 · 30s 107/349
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 217 runs, stalls over 5s 20/357986 loops, longest BTC price gap 21.8s · checks with no market quote 301/11337 (book fallback used 4659) · bad close samples 46 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 107/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 107/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 206/349 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 107 tickets at every delay (right 44/107): 5s -176.95 · 10s -179.04 · 20s -164.46 · 30s -151.63. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 71, of which right 46/71. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2152 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2140 | 66.3% | 65.7% | +0.006 | -0.013 to +0.025 | $+129.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 2143 | 67.2% | 67.9% | -0.007 | -0.027 to +0.012 | $-154.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1127 | 45.4% | 39.3% | +0.061 | +0.035 to +0.087 | $+685.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 476 | 62.2% | 51.2% | +0.110 | +0.067 to +0.153 | $+523.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2052 vs market 0.2110 -> **model is sharper**

## 3:30 left (2266 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2245 | 65.9% | 64.5% | +0.013 | -0.005 to +0.031 | $+299.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 2251 | 72.3% | 72.0% | +0.003 | -0.015 to +0.021 | $+70.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1325 | 37.4% | 33.4% | +0.040 | +0.017 to +0.063 | $+525.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 247 | 58.3% | 50.9% | +0.074 | +0.013 to +0.134 | $+182.60 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1856 vs market 0.1884 -> **model is sharper**

## 3:00 left (2277 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2245 | 67.3% | 64.0% | +0.032 | +0.016 to +0.049 | $+726.30 | PASSES |
| Lean (bet the side BTC is on now) | 2248 | 75.6% | 75.5% | +0.001 | -0.016 to +0.018 | $+25.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1464 | 32.0% | 28.9% | +0.031 | +0.011 to +0.051 | $+456.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1669 -> **model is sharper**

## 2:00 left (2276 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2107 | 60.8% | 59.4% | +0.014 | -0.001 to +0.030 | $+298.88 | NO EDGE |
| Lean (bet the side BTC is on now) | 2064 | 81.1% | 80.5% | +0.006 | -0.010 to +0.022 | $+128.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1720 | 21.0% | 19.5% | +0.016 | +0.000 to +0.031 | $+273.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 61 | 86.9% | 72.3% | +0.146 | +0.059 to +0.233 | $+88.94 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1305 -> **market is sharper**

## 1:00 left (2240 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1641 | 48.8% | 45.8% | +0.029 | +0.014 to +0.044 | $+476.49 | PASSES |
| Lean (bet the side BTC is on now) | 1346 | 85.2% | 81.4% | +0.038 | +0.020 to +0.057 | $+514.85 | PASSES |
| Edge (model beats the ask by 3c+) | 1996 | 14.1% | 11.4% | +0.027 | +0.015 to +0.038 | $+531.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0871 vs market 0.0913 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2362, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2361, bias $-4.71, sd $30.01 (set BASIS_SD near 30)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2658 | 1347 | 55% | 56% |
| 60%-70% | 2444 | 1475 | 65% | 69% |
| 70%-80% | 2034 | 1346 | 75% | 80% |
| 80%-90% | 4064 | 1772 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2319 | 11031 | 0.1573 | 0.1598 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2367 (2319 with decision logging, v16+)
- Markets with a signal: 799
- Alerts attempted: 355 · delivered: 349 · delivery failed: 6
- Simulated fills (quote available, size not verified): 107
- Expired alerts: 242 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 319 markets, would have won 207, +173.69 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 167 markets, would have won 129, +410.96 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 316/349 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2383 · valid comparisons: 2246
- Missing/untrusted: 46 sampling gaps (>6s hole or <20 samples), 83 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.68, typical gap $5.84, worst $109.38
- Coinbase would have named the wrong winner: 77/2246 (3.4%)
- Rounds settling within $10 of the target: 282, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 699, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1200, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 349 (goal: 300)
- Simulated paper trades: 107 · no-trade (expired/unconfirmed): 242
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/107 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -151.63 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 355
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1573 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 178/349 | 171 | 0 | +40.18 |
| 10s | 168/349 | 181 | 0 | +15.51 |
| 20s | 148/349 | 201 | 0 | -21.61 |
| 30s | 107/349 | 242 | 0 | -151.63 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 217 · loops: 357986 · loops over 5s: 20 (0.01%)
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
