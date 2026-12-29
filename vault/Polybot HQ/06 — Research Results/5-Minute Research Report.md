---
polybot_auto: true
updated: 2026-12-29 11:03 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-29 11:02 UTC | 44279 checkpoints logged | 39347 graded | 8991 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8943 settled rounds observed · 1170 alerts (1138 delivered) · **292 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 176/8538 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 888
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 8943 rounds -> model sharper
3. **Simulated profit after fees:** -331.95 on 292 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.50 to +0.23
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 292 trades at the live 0.11 coefficient -356.83 · zero fee -174.69. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 582/1138 · 10s 509/1138 · 20s 397/1138 · 30s 292/1138
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 858 runs, stalls over 5s 91/1415438 loops, longest BTC price gap 1162.7s · checks with no market quote 4817/44007 (book fallback used 14360) · bad close samples 190 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 292/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 292/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 696/1137 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 292 tickets at every delay (right 121/292): 5s -429.30 · 10s -435.92 · 20s -419.61 · 30s -331.95. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 290, of which right 197/290. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7025 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6977 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+407.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 6988 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+235.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3438 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2224.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1365 | 63.9% | 50.8% | +0.131 | +0.106 to +0.156 | $+1792.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7502 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7439 | 65.9% | 64.3% | +0.016 | +0.007 to +0.026 | $+1225.84 | PASSES |
| Lean (bet the side BTC is on now) | 7454 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+573.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4215 | 38.3% | 33.3% | +0.050 | +0.037 to +0.062 | $+2094.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 849 | 62.8% | 50.9% | +0.119 | +0.088 to +0.151 | $+1011.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1888 -> **model is sharper**

## 3:00 left (7726 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7629 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1982.81 | PASSES |
| Lean (bet the side BTC is on now) | 7645 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+614.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4749 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1815.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 85.8% | 72.2% | +0.136 | +0.095 to +0.178 | $+375.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (8544 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8022 | 61.6% | 59.3% | +0.023 | +0.016 to +0.031 | $+1881.13 | PASSES |
| Lean (bet the side BTC is on now) | 7909 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1595.95 | PASSES |
| Edge (model beats the ask by 3c+) | 6359 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1531.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 253 | 90.1% | 72.1% | +0.180 | +0.143 to +0.217 | $+454.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1312 -> **model is sharper**

## 1:00 left (8550 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6479 | 50.4% | 47.2% | +0.032 | +0.025 to +0.040 | $+2076.12 | PASSES |
| Lean (bet the side BTC is on now) | 5434 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2709.27 | PASSES |
| Edge (model beats the ask by 3c+) | 7531 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+2042.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8957, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8955, bias $-1.36, sd $31.91 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9595 | 4938 | 55% | 57% |
| 60%-70% | 8700 | 5351 | 65% | 71% |
| 70%-80% | 6968 | 4803 | 75% | 83% |
| 80%-90% | 14073 | 6589 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8943 | 39167 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8991 (8943 with decision logging, v16+)
- Markets with a signal: 2511
- Alerts attempted: 1170 · delivered: 1138 · delivery failed: 32
- Simulated fills (quote available, size not verified): 292
- Expired alerts: 846 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1006 markets, would have won 699, +1003.04 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 440 markets, would have won 353, +1188.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 58 markets, would have won 48, +109.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1083/1138 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9426 · valid comparisons: 8538
- Missing/untrusted: 190 sampling gaps (>6s hole or <20 samples), 660 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.68, worst $559.71
- Coinbase would have named the wrong winner: 176/8538 (2.1%)
- Rounds settling within $10 of the target: 1099, wrong winner 165 (15%)
- Rounds settling within $25 of the target: 2644, wrong winner 172 (7%)
- Rounds settling within $50 of the target: 4553, wrong winner 172 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1137 (goal: 300)
- Simulated paper trades: 292 · no-trade (expired/unconfirmed): 845
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 121/292 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -331.95 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1170
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 582/1137 | 555 | 0 | +666.65 |
| 10s | 509/1137 | 628 | 0 | +473.29 |
| 20s | 397/1137 | 740 | 0 | +8.78 |
| 30s | 292/1137 | 845 | 0 | -331.95 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 858 · loops: 1415438 · loops over 5s: 91 (0.01%)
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
