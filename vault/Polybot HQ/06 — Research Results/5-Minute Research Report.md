---
polybot_auto: true
updated: 2026-12-16 15:33 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-16 15:32 UTC | 27903 checkpoints logged | 26589 graded | 5676 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5628 settled rounds observed · 785 alerts (769 delivered) · **201 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 121/5375 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 515
2. **Model vs market accuracy (Brier, lower is better):** model 0.1546 vs market 0.1583 on 5628 rounds -> model sharper
3. **Simulated profit after fees:** -136.82 on 201 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.30 to +0.94
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 201 trades at the live 0.11 coefficient -154.09 · zero fee -27.50. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 379/769 · 10s 346/769 · 20s 294/769 · 30s 201/769
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 536 runs, stalls over 5s 53/884251 loops, longest BTC price gap 21.8s · checks with no market quote 1199/27631 (book fallback used 10521) · bad close samples 113 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 201/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 201/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 472/768 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 201 tickets at every delay (right 89/201): 5s -190.01 · 10s -196.20 · 20s -189.79 · 30s -136.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 178, of which right 124/178. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5068 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5028 | 66.0% | 65.7% | +0.004 | -0.009 to +0.016 | $+182.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 5031 | 67.9% | 67.9% | +0.000 | -0.012 to +0.013 | $+13.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2489 | 44.5% | 37.9% | +0.066 | +0.049 to +0.084 | $+1650.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 950 | 64.1% | 50.6% | +0.135 | +0.105 to +0.165 | $+1281.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2100 -> **model is sharper**

## 3:30 left (5334 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5281 | 66.1% | 64.6% | +0.015 | +0.004 to +0.027 | $+806.14 | PASSES |
| Lean (bet the side BTC is on now) | 5287 | 72.6% | 72.0% | +0.006 | -0.005 to +0.018 | $+327.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3028 | 36.9% | 32.4% | +0.045 | +0.030 to +0.060 | $+1350.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 570 | 62.8% | 51.3% | +0.115 | +0.077 to +0.154 | $+656.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1879 -> **model is sharper**

## 3:00 left (5387 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5307 | 66.3% | 63.6% | +0.027 | +0.016 to +0.038 | $+1433.38 | PASSES |
| Lean (bet the side BTC is on now) | 5314 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+282.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3388 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1356.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 194 | 84.0% | 72.1% | +0.119 | +0.067 to +0.171 | $+230.55 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1685 -> **model is sharper**

## 2:00 left (5424 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5057 | 61.9% | 59.8% | +0.021 | +0.011 to +0.031 | $+1060.15 | PASSES |
| Lean (bet the side BTC is on now) | 4974 | 82.6% | 80.3% | +0.022 | +0.012 to +0.032 | $+1116.75 | PASSES |
| Edge (model beats the ask by 3c+) | 4053 | 21.1% | 19.2% | +0.018 | +0.008 to +0.028 | $+740.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 141 | 92.2% | 73.0% | +0.192 | +0.146 to +0.237 | $+270.19 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1272 -> **market is sharper**

## 1:00 left (5376 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3991 | 49.3% | 46.5% | +0.028 | +0.019 to +0.038 | $+1119.98 | PASSES |
| Lean (bet the side BTC is on now) | 3304 | 86.8% | 81.9% | +0.049 | +0.038 to +0.060 | $+1615.17 | PASSES |
| Edge (model beats the ask by 3c+) | 4739 | 14.6% | 11.6% | +0.030 | +0.023 to +0.037 | $+1425.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5642, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5641, bias $-2.83, sd $32.47 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6505 | 3319 | 55% | 57% |
| 60%-70% | 6001 | 3605 | 65% | 70% |
| 70%-80% | 4756 | 3213 | 75% | 83% |
| 80%-90% | 9316 | 4239 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5628 | 26409 | 0.1546 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5676 (5628 with decision logging, v16+)
- Markets with a signal: 1692
- Alerts attempted: 785 · delivered: 769 · delivery failed: 16
- Simulated fills (quote available, size not verified): 201
- Expired alerts: 568 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 697 markets, would have won 478, +677.24 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 293 markets, would have won 236, +810.37 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 718/769 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5890 · valid comparisons: 5375
- Missing/untrusted: 113 sampling gaps (>6s hole or <20 samples), 364 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.76, typical gap $7.37, worst $359.05
- Coinbase would have named the wrong winner: 121/5375 (2.3%)
- Rounds settling within $10 of the target: 601, wrong winner 115 (19%)
- Rounds settling within $25 of the target: 1472, wrong winner 121 (8%)
- Rounds settling within $50 of the target: 2613, wrong winner 121 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 768 (goal: 300)
- Simulated paper trades: 201 · no-trade (expired/unconfirmed): 567
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 89/201 = 44% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -136.82 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 785
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 379/768 | 389 | 0 | +583.85 |
| 10s | 346/768 | 422 | 0 | +527.48 |
| 20s | 294/768 | 474 | 0 | +251.92 |
| 30s | 201/768 | 567 | 0 | -136.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 536 · loops: 884251 · loops over 5s: 53 (0.01%)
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
