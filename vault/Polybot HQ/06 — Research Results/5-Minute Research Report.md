---
polybot_auto: true
updated: 2026-12-17 09:35 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-17 09:34 UTC | 28899 checkpoints logged | 27509 graded | 5881 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5833 settled rounds observed · 811 alerts (795 delivered) · **209 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 125/5569 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 529
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5833 rounds -> model sharper
3. **Simulated profit after fees:** -134.93 on 209 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.26 to +0.97
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 209 trades at the live 0.11 coefficient -152.94 · zero fee -20.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 395/795 · 10s 358/795 · 20s 303/795 · 30s 209/795
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 555 runs, stalls over 5s 54/915600 loops, longest BTC price gap 21.8s · checks with no market quote 1278/28627 (book fallback used 10838) · bad close samples 117 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 209/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 209/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 489/794 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 209 tickets at every delay (right 92/209): 5s -204.28 · 10s -210.45 · 20s -204.06 · 30s -134.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 186, of which right 130/186. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5240 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5200 | 66.0% | 65.8% | +0.003 | -0.010 to +0.015 | $+144.39 | NO EDGE |
| Lean (bet the side BTC is on now) | 5203 | 67.9% | 68.0% | -0.000 | -0.013 to +0.012 | $-21.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2564 | 44.2% | 37.8% | +0.064 | +0.047 to +0.081 | $+1634.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 971 | 63.9% | 50.6% | +0.132 | +0.102 to +0.162 | $+1283.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2095 -> **model is sharper**

## 3:30 left (5509 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5456 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+728.63 | PASSES |
| Lean (bet the side BTC is on now) | 5462 | 72.6% | 72.1% | +0.006 | -0.006 to +0.017 | $+302.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3131 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1414.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 586 | 63.0% | 51.1% | +0.119 | +0.081 to +0.157 | $+695.90 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5568 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5487 | 66.1% | 63.6% | +0.026 | +0.015 to +0.036 | $+1401.05 | PASSES |
| Lean (bet the side BTC is on now) | 5495 | 75.8% | 75.4% | +0.005 | -0.006 to +0.015 | $+249.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3494 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1365.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 201 | 84.1% | 72.1% | +0.119 | +0.068 to +0.171 | $+239.91 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1687 -> **model is sharper**

## 2:00 left (5622 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5244 | 62.0% | 59.8% | +0.022 | +0.013 to +0.032 | $+1167.11 | PASSES |
| Lean (bet the side BTC is on now) | 5159 | 82.5% | 80.3% | +0.021 | +0.012 to +0.031 | $+1103.81 | PASSES |
| Edge (model beats the ask by 3c+) | 4211 | 21.3% | 19.3% | +0.019 | +0.009 to +0.029 | $+816.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 149 | 92.6% | 72.8% | +0.198 | +0.155 to +0.241 | $+295.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1280 -> **model is sharper**

## 1:00 left (5570 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4140 | 49.3% | 46.5% | +0.028 | +0.018 to +0.037 | $+1148.29 | PASSES |
| Lean (bet the side BTC is on now) | 3436 | 86.8% | 82.0% | +0.049 | +0.037 to +0.060 | $+1668.72 | PASSES |
| Edge (model beats the ask by 3c+) | 4911 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1467.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5847, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=5846, bias $-2.75, sd $32.23 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6704 | 3421 | 55% | 57% |
| 60%-70% | 6218 | 3733 | 65% | 70% |
| 70%-80% | 4931 | 3329 | 75% | 83% |
| 80%-90% | 9645 | 4391 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5833 | 27329 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5881 (5833 with decision logging, v16+)
- Markets with a signal: 1742
- Alerts attempted: 811 · delivered: 795 · delivery failed: 16
- Simulated fills (quote available, size not verified): 209
- Expired alerts: 586 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 714 markets, would have won 490, +686.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 302 markets, would have won 243, +829.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 744/795 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6098 · valid comparisons: 5569
- Missing/untrusted: 117 sampling gaps (>6s hole or <20 samples), 374 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.27, worst $359.05
- Coinbase would have named the wrong winner: 125/5569 (2.2%)
- Rounds settling within $10 of the target: 629, wrong winner 119 (19%)
- Rounds settling within $25 of the target: 1537, wrong winner 125 (8%)
- Rounds settling within $50 of the target: 2718, wrong winner 125 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 794 (goal: 300)
- Simulated paper trades: 209 · no-trade (expired/unconfirmed): 585
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/209 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -134.93 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 811
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 395/794 | 399 | 0 | +617.73 |
| 10s | 358/794 | 436 | 0 | +509.93 |
| 20s | 303/794 | 491 | 0 | +227.19 |
| 30s | 209/794 | 585 | 0 | -134.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 555 · loops: 915600 · loops over 5s: 54 (0.01%)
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
