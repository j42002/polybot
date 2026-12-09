---
polybot_auto: true
updated: 2026-12-09 11:50 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-09 11:49 UTC | 18714 checkpoints logged | 18019 graded | 3813 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3765 settled rounds observed · 560 alerts (552 delivered) · **146 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 92/3597 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 302
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1579 on 3765 rounds -> model sharper
3. **Simulated profit after fees:** -167.23 on 146 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.06 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 146 trades at the live 0.11 coefficient -179.78 · zero fee -87.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 255/552 · 10s 237/552 · 20s 200/552 · 30s 146/552
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 355 runs, stalls over 5s 33/585658 loops, longest BTC price gap 21.8s · checks with no market quote 582/18442 (book fallback used 7072) · bad close samples 75 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 146/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 146/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 336/551 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 146 tickets at every delay (right 61/146): 5s -204.43 · 10s -210.89 · 20s -196.83 · 30s -167.23. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 109, of which right 77/109. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3438 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3401 | 66.6% | 65.6% | +0.011 | -0.005 to +0.026 | $+363.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 3404 | 67.9% | 67.7% | +0.002 | -0.013 to +0.018 | $+71.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1731 | 44.8% | 38.1% | +0.068 | +0.047 to +0.088 | $+1168.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 683 | 63.4% | 50.5% | +0.129 | +0.093 to +0.165 | $+880.80 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2110 -> **model is sharper**

## 3:30 left (3642 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3594 | 66.5% | 64.6% | +0.020 | +0.006 to +0.034 | $+703.48 | PASSES |
| Lean (bet the side BTC is on now) | 3600 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+392.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2094 | 37.2% | 32.8% | +0.044 | +0.026 to +0.062 | $+922.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 403 | 62.3% | 51.5% | +0.108 | +0.062 to +0.154 | $+436.43 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1860 -> **model is sharper**

## 3:00 left (3666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3600 | 66.9% | 64.0% | +0.029 | +0.016 to +0.042 | $+1043.40 | PASSES |
| Lean (bet the side BTC is on now) | 3604 | 75.9% | 75.4% | +0.005 | -0.008 to +0.018 | $+182.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2328 | 31.4% | 27.9% | +0.034 | +0.019 to +0.050 | $+801.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 143 | 87.4% | 72.2% | +0.152 | +0.096 to +0.207 | $+217.19 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1666 -> **model is sharper**

## 2:00 left (3663 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3379 | 61.0% | 59.0% | +0.020 | +0.008 to +0.032 | $+688.61 | PASSES |
| Lean (bet the side BTC is on now) | 3312 | 82.2% | 80.3% | +0.019 | +0.007 to +0.031 | $+633.24 | PASSES |
| Edge (model beats the ask by 3c+) | 2764 | 20.7% | 19.2% | +0.016 | +0.003 to +0.028 | $+431.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 93 | 90.3% | 73.1% | +0.173 | +0.112 to +0.233 | $+160.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1268 -> **market is sharper**

## 1:00 left (3610 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2653 | 49.5% | 46.0% | +0.035 | +0.024 to +0.047 | $+935.28 | PASSES |
| Lean (bet the side BTC is on now) | 2169 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1121.48 | PASSES |
| Edge (model beats the ask by 3c+) | 3184 | 14.7% | 11.7% | +0.030 | +0.022 to +0.039 | $+965.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3782, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3781, bias $-4.24, sd $36.53 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4430 | 2235 | 55% | 57% |
| 60%-70% | 3965 | 2401 | 65% | 71% |
| 70%-80% | 3219 | 2156 | 75% | 82% |
| 80%-90% | 6394 | 2850 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3765 | 17839 | 0.1542 | 0.1579 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3813 (3765 with decision logging, v16+)
- Markets with a signal: 1200
- Alerts attempted: 560 · delivered: 552 · delivery failed: 8
- Simulated fills (quote available, size not verified): 146
- Expired alerts: 406 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 480 markets, would have won 327, +433.38 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 223 markets, would have won 178, +607.67 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 511/552 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3899 · valid comparisons: 3597
- Missing/untrusted: 75 sampling gaps (>6s hole or <20 samples), 195 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.57, typical gap $8.13, worst $359.05
- Coinbase would have named the wrong winner: 92/3597 (2.6%)
- Rounds settling within $10 of the target: 367, wrong winner 86 (23%)
- Rounds settling within $25 of the target: 925, wrong winner 92 (10%)
- Rounds settling within $50 of the target: 1648, wrong winner 92 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 551 (goal: 300)
- Simulated paper trades: 146 · no-trade (expired/unconfirmed): 405
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 61/146 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -167.23 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 560
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1587 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 255/551 | 296 | 0 | +267.68 |
| 10s | 237/551 | 314 | 0 | +214.91 |
| 20s | 200/551 | 351 | 0 | +32.07 |
| 30s | 146/551 | 405 | 0 | -167.23 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 355 · loops: 585658 · loops over 5s: 33 (0.01%)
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
