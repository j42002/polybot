---
polybot_auto: true
updated: 2026-12-19 23:21 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 23:20 UTC | 32070 checkpoints logged | 29691 graded | 6520 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6472 settled rounds observed · 859 alerts (843 delivered) · **224 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 138/6181 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 630
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 6472 rounds -> model sharper
3. **Simulated profit after fees:** -182.34 on 224 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.38 to +0.76
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 224 trades at the live 0.11 coefficient -201.67 · zero fee -59.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 422/843 · 10s 380/843 · 20s 319/843 · 30s 224/843
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 620 runs, stalls over 5s 60/1022837 loops, longest BTC price gap 1162.7s · checks with no market quote 2269/31798 (book fallback used 11172) · bad close samples 143 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 224/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 224/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 517/842 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 224 tickets at every delay (right 96/224): 5s -268.76 · 10s -274.37 · 20s -267.98 · 30s -182.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 198, of which right 137/198. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5505 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5460 | 66.0% | 65.6% | +0.004 | -0.009 to +0.016 | $+193.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 5468 | 68.0% | 67.8% | +0.001 | -0.011 to +0.014 | $+80.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2692 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1668.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1034 | 63.5% | 50.6% | +0.130 | +0.101 to +0.158 | $+1340.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2034 vs market 0.2089 -> **model is sharper**

## 3:30 left (5827 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5768 | 65.8% | 64.6% | +0.012 | +0.001 to +0.024 | $+719.16 | PASSES |
| Lean (bet the side BTC is on now) | 5780 | 72.8% | 72.0% | +0.007 | -0.004 to +0.019 | $+425.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3304 | 37.1% | 32.6% | +0.046 | +0.031 to +0.060 | $+1504.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 627 | 63.3% | 51.0% | +0.123 | +0.086 to +0.160 | $+771.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1879 -> **model is sharper**

## 3:00 left (5927 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5840 | 66.2% | 63.7% | +0.024 | +0.014 to +0.035 | $+1427.51 | PASSES |
| Lean (bet the side BTC is on now) | 5854 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+256.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3720 | 31.7% | 27.9% | +0.038 | +0.025 to +0.051 | $+1414.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 216 | 84.3% | 72.2% | +0.120 | +0.071 to +0.169 | $+260.07 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1682 -> **model is sharper**

## 2:00 left (6248 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5828 | 61.8% | 59.4% | +0.024 | +0.015 to +0.033 | $+1391.50 | PASSES |
| Lean (bet the side BTC is on now) | 5748 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1246.64 | PASSES |
| Edge (model beats the ask by 3c+) | 4686 | 21.6% | 19.6% | +0.020 | +0.011 to +0.030 | $+958.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 173 | 91.3% | 72.8% | +0.186 | +0.143 to +0.228 | $+320.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1283 -> **model is sharper**

## 1:00 left (6184 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4613 | 49.3% | 46.4% | +0.030 | +0.021 to +0.038 | $+1361.75 | PASSES |
| Lean (bet the side BTC is on now) | 3843 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1909.86 | PASSES |
| Edge (model beats the ask by 3c+) | 5450 | 14.9% | 11.9% | +0.030 | +0.023 to +0.037 | $+1629.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0824 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6486, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6484, bias $-1.73, sd $35.39 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7165 | 3678 | 55% | 57% |
| 60%-70% | 6639 | 4028 | 65% | 70% |
| 70%-80% | 5289 | 3594 | 75% | 83% |
| 80%-90% | 10587 | 4857 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6472 | 29511 | 0.1538 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6520 (6472 with decision logging, v16+)
- Markets with a signal: 1870
- Alerts attempted: 859 · delivered: 843 · delivery failed: 16
- Simulated fills (quote available, size not verified): 224
- Expired alerts: 619 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 771 markets, would have won 532, +750.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 333 markets, would have won 266, +897.89 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 34 markets, would have won 26, +47.35 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 792/843 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6811 · valid comparisons: 6181
- Missing/untrusted: 143 sampling gaps (>6s hole or <20 samples), 449 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.00, typical gap $17.13, worst $559.71
- Coinbase would have named the wrong winner: 138/6181 (2.2%)
- Rounds settling within $10 of the target: 713, wrong winner 127 (18%)
- Rounds settling within $25 of the target: 1739, wrong winner 134 (8%)
- Rounds settling within $50 of the target: 3065, wrong winner 134 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 842 (goal: 300)
- Simulated paper trades: 224 · no-trade (expired/unconfirmed): 618
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/224 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -182.34 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 859
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 422/842 | 420 | 0 | +563.12 |
| 10s | 380/842 | 462 | 0 | +476.71 |
| 20s | 319/842 | 523 | 0 | +152.65 |
| 30s | 224/842 | 618 | 0 | -182.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 620 · loops: 1022837 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
