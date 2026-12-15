---
polybot_auto: true
updated: 2026-12-15 08:13 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-15 08:13 UTC | 26278 checkpoints logged | 24969 graded | 5342 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5294 settled rounds observed · 752 alerts (737 delivered) · **193 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/5060 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 467
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5294 rounds -> model sharper
3. **Simulated profit after fees:** -136.83 on 193 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.37 to +0.95
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 193 trades at the live 0.11 coefficient -153.41 · zero fee -31.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 355/737 · 10s 325/737 · 20s 279/737 · 30s 193/737
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 503 runs, stalls over 5s 50/829810 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26006 (book fallback used 9779) · bad close samples 106 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 193/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 193/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 450/736 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 193 tickets at every delay (right 85/193): 5s -192.98 · 10s -199.17 · 20s -192.76 · 30s -136.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 162, of which right 111/162. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4741 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4701 | 66.2% | 65.6% | +0.007 | -0.007 to +0.020 | $+305.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 4704 | 67.9% | 67.8% | +0.000 | -0.013 to +0.013 | $+16.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2331 | 44.7% | 38.1% | +0.065 | +0.047 to +0.083 | $+1523.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 896 | 63.4% | 50.7% | +0.127 | +0.096 to +0.158 | $+1139.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2097 -> **model is sharper**

## 3:30 left (5005 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4953 | 66.4% | 64.5% | +0.019 | +0.007 to +0.031 | $+954.84 | PASSES |
| Lean (bet the side BTC is on now) | 4959 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+355.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2841 | 37.3% | 32.7% | +0.046 | +0.031 to +0.062 | $+1312.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 548 | 62.6% | 51.5% | +0.111 | +0.072 to +0.150 | $+608.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1875 -> **model is sharper**

## 3:00 left (5059 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4982 | 66.3% | 63.5% | +0.028 | +0.017 to +0.040 | $+1411.29 | PASSES |
| Lean (bet the side BTC is on now) | 4989 | 75.8% | 75.3% | +0.005 | -0.006 to +0.016 | $+246.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3181 | 32.3% | 28.1% | +0.042 | +0.028 to +0.055 | $+1326.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1686 -> **model is sharper**

## 2:00 left (5103 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4755 | 61.7% | 59.5% | +0.022 | +0.012 to +0.032 | $+1049.58 | PASSES |
| Lean (bet the side BTC is on now) | 4675 | 82.5% | 80.2% | +0.023 | +0.013 to +0.033 | $+1077.57 | PASSES |
| Edge (model beats the ask by 3c+) | 3813 | 21.1% | 19.4% | +0.017 | +0.006 to +0.027 | $+638.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 132 | 91.7% | 73.1% | +0.186 | +0.138 to +0.234 | $+245.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1272 -> **market is sharper**

## 1:00 left (5061 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3755 | 49.6% | 46.5% | +0.031 | +0.021 to +0.041 | $+1171.61 | PASSES |
| Lean (bet the side BTC is on now) | 3107 | 86.9% | 81.7% | +0.052 | +0.040 to +0.063 | $+1605.47 | PASSES |
| Edge (model beats the ask by 3c+) | 4455 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1325.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5308, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5307, bias $-2.85, sd $32.86 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6108 | 3110 | 55% | 57% |
| 60%-70% | 5609 | 3376 | 65% | 70% |
| 70%-80% | 4464 | 3008 | 75% | 83% |
| 80%-90% | 8777 | 3990 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5294 | 24789 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5342 (5294 with decision logging, v16+)
- Markets with a signal: 1603
- Alerts attempted: 752 · delivered: 737 · delivery failed: 15
- Simulated fills (quote available, size not verified): 193
- Expired alerts: 544 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 649 markets, would have won 440, +565.38 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 281 markets, would have won 225, +766.26 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 686/737 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5527 · valid comparisons: 5060
- Missing/untrusted: 106 sampling gaps (>6s hole or <20 samples), 323 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.85, typical gap $7.55, worst $359.05
- Coinbase would have named the wrong winner: 119/5060 (2.4%)
- Rounds settling within $10 of the target: 568, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1398, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2481, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 736 (goal: 300)
- Simulated paper trades: 193 · no-trade (expired/unconfirmed): 543
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/193 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -136.83 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 752
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 355/736 | 381 | 0 | +465.78 |
| 10s | 325/736 | 411 | 0 | +420.06 |
| 20s | 279/736 | 457 | 0 | +188.99 |
| 30s | 193/736 | 543 | 0 | -136.83 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 503 · loops: 829810 · loops over 5s: 50 (0.01%)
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
