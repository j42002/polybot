---
polybot_auto: true
updated: 2026-12-10 01:29 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-10 01:06 UTC | 19442 checkpoints logged | 18729 graded | 3962 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3914 settled rounds observed · 591 alerts (583 delivered) · **152 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3738 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 315
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 3914 rounds -> model sharper
3. **Simulated profit after fees:** -168.43 on 152 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.98 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 152 trades at the live 0.11 coefficient -181.52 · zero fee -85.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 266/583 · 10s 246/583 · 20s 209/583 · 30s 152/583
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 369 runs, stalls over 5s 33/608757 loops, longest BTC price gap 21.8s · checks with no market quote 599/19170 (book fallback used 7367) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 152/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 152/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 355/582 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 152 tickets at every delay (right 64/152): 5s -207.50 · 10s -215.29 · 20s -202.61 · 30s -168.43. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3576 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3539 | 66.2% | 65.5% | +0.007 | -0.008 to +0.022 | $+254.33 | NO EDGE |
| Lean (bet the side BTC is on now) | 3542 | 67.8% | 67.6% | +0.002 | -0.013 to +0.017 | $+57.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1801 | 44.8% | 38.1% | +0.067 | +0.046 to +0.087 | $+1199.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 714 | 62.9% | 50.6% | +0.123 | +0.088 to +0.158 | $+879.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2116 -> **model is sharper**

## 3:30 left (3786 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3738 | 66.3% | 64.4% | +0.020 | +0.006 to +0.033 | $+729.12 | PASSES |
| Lean (bet the side BTC is on now) | 3744 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+398.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2176 | 38.0% | 32.9% | +0.050 | +0.033 to +0.068 | $+1098.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 420 | 63.1% | 51.4% | +0.117 | +0.073 to +0.162 | $+493.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1832 vs market 0.1876 -> **model is sharper**

## 3:00 left (3810 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3743 | 67.1% | 63.8% | +0.033 | +0.020 to +0.046 | $+1217.08 | PASSES |
| Lean (bet the side BTC is on now) | 3747 | 75.9% | 75.3% | +0.006 | -0.007 to +0.019 | $+216.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2413 | 31.7% | 28.1% | +0.036 | +0.021 to +0.052 | $+878.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1672 -> **model is sharper**

## 2:00 left (3807 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3517 | 61.5% | 59.2% | +0.023 | +0.012 to +0.035 | $+825.46 | PASSES |
| Lean (bet the side BTC is on now) | 3449 | 82.3% | 80.3% | +0.020 | +0.008 to +0.032 | $+690.74 | PASSES |
| Edge (model beats the ask by 3c+) | 2863 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+434.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 90.5% | 73.1% | +0.175 | +0.115 to +0.234 | $+166.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1264 -> **market is sharper**

## 1:00 left (3750 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2757 | 49.2% | 45.8% | +0.034 | +0.023 to +0.046 | $+941.73 | PASSES |
| Lean (bet the side BTC is on now) | 2253 | 86.5% | 81.3% | +0.052 | +0.038 to +0.066 | $+1175.59 | PASSES |
| Edge (model beats the ask by 3c+) | 3308 | 14.6% | 11.6% | +0.030 | +0.021 to +0.039 | $+990.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3931, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3930, bias $-4.08, sd $36.36 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4625 | 2333 | 55% | 57% |
| 60%-70% | 4137 | 2505 | 65% | 70% |
| 70%-80% | 3348 | 2245 | 75% | 82% |
| 80%-90% | 6608 | 2952 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3914 | 18549 | 0.1546 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3962 (3914 with decision logging, v16+)
- Markets with a signal: 1252
- Alerts attempted: 591 · delivered: 583 · delivery failed: 8
- Simulated fills (quote available, size not verified): 152
- Expired alerts: 431 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 497 markets, would have won 340, +453.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 231 markets, would have won 183, +618.64 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 540/583 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4053 · valid comparisons: 3738
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 206 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.33, typical gap $8.12, worst $359.05
- Coinbase would have named the wrong winner: 94/3738 (2.5%)
- Rounds settling within $10 of the target: 383, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 958, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1702, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 582 (goal: 300)
- Simulated paper trades: 152 · no-trade (expired/unconfirmed): 430
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 64/152 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -168.43 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 591
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1601 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 266/582 | 316 | 0 | +278.76 |
| 10s | 246/582 | 336 | 0 | +217.21 |
| 20s | 209/582 | 373 | 0 | +32.99 |
| 30s | 152/582 | 430 | 0 | -168.43 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 369 · loops: 608757 · loops over 5s: 33 (0.01%)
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
