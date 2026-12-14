---
polybot_auto: true
updated: 2026-12-14 21:52 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-14 21:47 UTC | 25704 checkpoints logged | 24393 graded | 5223 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5175 settled rounds observed · 746 alerts (731 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4948 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 458
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1585 on 5175 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 350/731 · 10s 321/731 · 20s 275/731 · 30s 192/731
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 492 runs, stalls over 5s 50/811660 loops, longest BTC price gap 21.8s · checks with no market quote 1197/25432 (book fallback used 9535) · bad close samples 103 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 447/730 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 158, of which right 108/158. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4585 | 66.0% | 65.6% | +0.004 | -0.009 to +0.018 | $+203.72 | NO EDGE |
| Lean (bet the side BTC is on now) | 4588 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+46.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2285 | 44.9% | 38.1% | +0.068 | +0.049 to +0.086 | $+1545.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 880 | 63.5% | 50.7% | +0.129 | +0.097 to +0.160 | $+1131.68 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2102 -> **model is sharper**

## 3:30 left (4889 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4837 | 66.3% | 64.4% | +0.018 | +0.006 to +0.030 | $+882.91 | PASSES |
| Lean (bet the side BTC is on now) | 4843 | 72.5% | 71.9% | +0.006 | -0.006 to +0.018 | $+293.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2782 | 37.6% | 32.8% | +0.048 | +0.032 to +0.064 | $+1333.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 541 | 62.8% | 51.5% | +0.114 | +0.074 to +0.153 | $+614.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1881 -> **model is sharper**

## 3:00 left (4942 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4865 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1362.14 | PASSES |
| Lean (bet the side BTC is on now) | 4872 | 75.7% | 75.2% | +0.004 | -0.007 to +0.016 | $+208.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3110 | 32.4% | 28.2% | +0.043 | +0.029 to +0.057 | $+1331.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 184 | 83.7% | 72.2% | +0.115 | +0.061 to +0.169 | $+211.84 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1691 -> **model is sharper**

## 2:00 left (4989 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4644 | 61.7% | 59.5% | +0.023 | +0.012 to +0.033 | $+1051.64 | PASSES |
| Lean (bet the side BTC is on now) | 4567 | 82.6% | 80.3% | +0.024 | +0.013 to +0.034 | $+1081.18 | PASSES |
| Edge (model beats the ask by 3c+) | 3723 | 21.1% | 19.4% | +0.017 | +0.006 to +0.027 | $+626.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 92.1% | 73.1% | +0.190 | +0.143 to +0.238 | $+241.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1270 -> **market is sharper**

## 1:00 left (4948 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3671 | 49.6% | 46.5% | +0.030 | +0.020 to +0.040 | $+1107.50 | PASSES |
| Lean (bet the side BTC is on now) | 3036 | 86.9% | 81.7% | +0.051 | +0.039 to +0.063 | $+1557.80 | PASSES |
| Edge (model beats the ask by 3c+) | 4356 | 14.6% | 11.7% | +0.030 | +0.022 to +0.037 | $+1286.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5189, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5188, bias $-2.89, sd $33.02 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5960 | 3039 | 55% | 57% |
| 60%-70% | 5482 | 3304 | 65% | 70% |
| 70%-80% | 4368 | 2941 | 75% | 83% |
| 80%-90% | 8572 | 3896 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5175 | 24213 | 0.1545 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5223 (5175 with decision logging, v16+)
- Markets with a signal: 1576
- Alerts attempted: 746 · delivered: 731 · delivery failed: 15
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 539 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 631 markets, would have won 429, +556.13 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 279 markets, would have won 224, +766.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 680/731 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5406 · valid comparisons: 4948
- Missing/untrusted: 103 sampling gaps (>6s hole or <20 samples), 317 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.91, typical gap $7.61, worst $359.05
- Coinbase would have named the wrong winner: 119/4948 (2.4%)
- Rounds settling within $10 of the target: 561, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1380, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2429, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 730 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 538
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 746
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 350/730 | 380 | 0 | +446.58 |
| 10s | 321/730 | 409 | 0 | +408.34 |
| 20s | 275/730 | 455 | 0 | +177.27 |
| 30s | 192/730 | 538 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 492 · loops: 811660 · loops over 5s: 50 (0.01%)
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
