---
polybot_auto: true
updated: 2026-12-10 03:00 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-10 03:00 UTC | 19548 checkpoints logged | 18834 graded | 3983 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3935 settled rounds observed · 598 alerts (590 delivered) · **154 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3760 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 315
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 3935 rounds -> model sharper
3. **Simulated profit after fees:** -189.45 on 154 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.08 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 154 trades at the live 0.11 coefficient -202.70 · zero fee -105.66. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 268/590 · 10s 248/590 · 20s 211/590 · 30s 154/590
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 371 runs, stalls over 5s 33/612057 loops, longest BTC price gap 21.8s · checks with no market quote 601/19276 (book fallback used 7401) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 154/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 154/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 357/588 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 154 tickets at every delay (right 64/154): 5s -228.51 · 10s -236.30 · 20s -223.62 · 30s -189.45. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 114, of which right 80/114. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3597 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3560 | 66.2% | 65.5% | +0.007 | -0.008 to +0.022 | $+244.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 3563 | 67.9% | 67.6% | +0.002 | -0.013 to +0.017 | $+83.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1813 | 44.7% | 38.1% | +0.065 | +0.045 to +0.086 | $+1186.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 719 | 62.9% | 50.6% | +0.123 | +0.088 to +0.158 | $+883.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2114 -> **model is sharper**

## 3:30 left (3807 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3759 | 66.3% | 64.4% | +0.019 | +0.005 to +0.033 | $+719.83 | PASSES |
| Lean (bet the side BTC is on now) | 3765 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+397.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2187 | 37.8% | 32.9% | +0.049 | +0.031 to +0.067 | $+1070.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 423 | 62.6% | 51.4% | +0.113 | +0.068 to +0.158 | $+477.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1831 vs market 0.1873 -> **model is sharper**

## 3:00 left (3831 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3764 | 67.1% | 63.8% | +0.032 | +0.019 to +0.045 | $+1220.18 | PASSES |
| Lean (bet the side BTC is on now) | 3768 | 76.0% | 75.4% | +0.006 | -0.007 to +0.019 | $+221.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2427 | 31.6% | 28.1% | +0.036 | +0.020 to +0.051 | $+870.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1671 -> **model is sharper**

## 2:00 left (3828 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3533 | 61.5% | 59.2% | +0.023 | +0.011 to +0.035 | $+817.04 | PASSES |
| Lean (bet the side BTC is on now) | 3465 | 82.3% | 80.3% | +0.020 | +0.008 to +0.032 | $+692.75 | PASSES |
| Edge (model beats the ask by 3c+) | 2880 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+429.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1262 -> **market is sharper**

## 1:00 left (3771 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2770 | 49.2% | 45.8% | +0.034 | +0.023 to +0.046 | $+955.12 | PASSES |
| Lean (bet the side BTC is on now) | 2264 | 86.5% | 81.3% | +0.052 | +0.038 to +0.066 | $+1183.36 | PASSES |
| Edge (model beats the ask by 3c+) | 3328 | 14.6% | 11.6% | +0.030 | +0.021 to +0.039 | $+1001.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3952, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3951, bias $-4.08, sd $36.35 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4648 | 2346 | 55% | 57% |
| 60%-70% | 4159 | 2519 | 65% | 70% |
| 70%-80% | 3367 | 2259 | 75% | 82% |
| 80%-90% | 6649 | 2970 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3935 | 18654 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3983 (3935 with decision logging, v16+)
- Markets with a signal: 1261
- Alerts attempted: 598 · delivered: 590 · delivery failed: 8
- Simulated fills (quote available, size not verified): 154
- Expired alerts: 436 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 500 markets, would have won 342, +455.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 232 markets, would have won 184, +622.21 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 547/590 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4075 · valid comparisons: 3760
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 206 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.28, typical gap $8.12, worst $359.05
- Coinbase would have named the wrong winner: 94/3760 (2.5%)
- Rounds settling within $10 of the target: 385, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 960, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1709, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 588 (goal: 300)
- Simulated paper trades: 154 · no-trade (expired/unconfirmed): 434
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 64/154 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -189.45 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 598
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1604 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 268/588 | 320 | 0 | +257.75 |
| 10s | 248/588 | 340 | 0 | +196.20 |
| 20s | 211/588 | 377 | 0 | +11.98 |
| 30s | 154/588 | 434 | 0 | -189.45 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 371 · loops: 612057 · loops over 5s: 33 (0.01%)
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
