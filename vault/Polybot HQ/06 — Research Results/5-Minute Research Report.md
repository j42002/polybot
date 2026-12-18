---
polybot_auto: true
updated: 2026-12-18 01:52 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-18 01:42 UTC | 29620 checkpoints logged | 27997 graded | 6026 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5978 settled rounds observed · 823 alerts (807 delivered) · **212 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 126/5707 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 578
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1585 on 5978 rounds -> model sharper
3. **Simulated profit after fees:** -166.56 on 212 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.38 to +0.81
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 212 trades at the live 0.11 coefficient -184.83 · zero fee -50.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 403/807 · 10s 363/807 · 20s 306/807 · 30s 212/807
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 572 runs, stalls over 5s 54/943650 loops, longest BTC price gap 21.8s · checks with no market quote 1511/29348 (book fallback used 10915) · bad close samples 121 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 212/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 212/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 496/806 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 212 tickets at every delay (right 92/212): 5s -235.93 · 10s -242.10 · 20s -235.69 · 30s -166.56. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 191, of which right 133/191. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5299 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5259 | 65.9% | 65.7% | +0.002 | -0.010 to +0.014 | $+109.02 | NO EDGE |
| Lean (bet the side BTC is on now) | 5262 | 68.0% | 67.9% | +0.001 | -0.011 to +0.013 | $+46.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2592 | 44.3% | 37.9% | +0.064 | +0.047 to +0.081 | $+1658.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 986 | 63.8% | 50.6% | +0.132 | +0.102 to +0.161 | $+1299.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (5577 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5524 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+721.06 | PASSES |
| Lean (bet the side BTC is on now) | 5530 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+297.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3166 | 36.8% | 32.4% | +0.045 | +0.030 to +0.059 | $+1416.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 593 | 62.9% | 51.1% | +0.118 | +0.080 to +0.156 | $+698.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1882 -> **model is sharper**

## 3:00 left (5646 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5565 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1408.44 | PASSES |
| Lean (bet the side BTC is on now) | 5573 | 75.8% | 75.4% | +0.005 | -0.006 to +0.015 | $+252.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3539 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1414.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 205 | 84.4% | 72.2% | +0.122 | +0.071 to +0.172 | $+249.12 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1688 -> **model is sharper**

## 2:00 left (5765 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5379 | 61.9% | 59.6% | +0.023 | +0.013 to +0.032 | $+1225.61 | PASSES |
| Lean (bet the side BTC is on now) | 5293 | 82.4% | 80.3% | +0.021 | +0.012 to +0.031 | $+1130.60 | PASSES |
| Edge (model beats the ask by 3c+) | 4323 | 21.4% | 19.3% | +0.021 | +0.011 to +0.030 | $+887.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 153 | 92.2% | 72.7% | +0.195 | +0.151 to +0.238 | $+297.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1285 -> **model is sharper**

## 1:00 left (5710 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4249 | 49.3% | 46.4% | +0.028 | +0.019 to +0.037 | $+1198.98 | PASSES |
| Lean (bet the side BTC is on now) | 3528 | 86.7% | 81.9% | +0.048 | +0.037 to +0.059 | $+1707.38 | PASSES |
| Edge (model beats the ask by 3c+) | 5034 | 14.8% | 11.8% | +0.030 | +0.023 to +0.038 | $+1535.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0818 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5992, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5991, bias $-2.68, sd $32.04 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6813 | 3485 | 55% | 58% |
| 60%-70% | 6323 | 3810 | 65% | 70% |
| 70%-80% | 5001 | 3381 | 75% | 83% |
| 80%-90% | 9849 | 4495 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5978 | 27817 | 0.1546 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6026 (5978 with decision logging, v16+)
- Markets with a signal: 1768
- Alerts attempted: 823 · delivered: 807 · delivery failed: 16
- Simulated fills (quote available, size not verified): 212
- Expired alerts: 595 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 725 markets, would have won 498, +697.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 307 markets, would have won 247, +842.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 756/807 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6285 · valid comparisons: 5707
- Missing/untrusted: 121 sampling gaps (>6s hole or <20 samples), 419 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.74, typical gap $7.19, worst $359.05
- Coinbase would have named the wrong winner: 126/5707 (2.2%)
- Rounds settling within $10 of the target: 643, wrong winner 120 (19%)
- Rounds settling within $25 of the target: 1575, wrong winner 126 (8%)
- Rounds settling within $50 of the target: 2793, wrong winner 126 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 806 (goal: 300)
- Simulated paper trades: 212 · no-trade (expired/unconfirmed): 594
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/212 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -166.56 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 823
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 403/806 | 403 | 0 | +581.68 |
| 10s | 363/806 | 443 | 0 | +473.85 |
| 20s | 306/806 | 500 | 0 | +195.56 |
| 30s | 212/806 | 594 | 0 | -166.56 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 572 · loops: 943650 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
