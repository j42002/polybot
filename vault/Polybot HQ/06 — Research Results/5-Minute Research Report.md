---
polybot_auto: true
updated: 2026-12-21 01:01 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 01:01 UTC | 33480 checkpoints logged | 30786 graded | 6802 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6754 settled rounds observed · 900 alerts (881 delivered) · **230 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 143/6450 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 658
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6754 rounds -> model sharper
3. **Simulated profit after fees:** -214.99 on 230 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 230 trades at the live 0.11 coefficient -234.79 · zero fee -89.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 435/881 · 10s 388/881 · 20s 325/881 · 30s 230/881
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 647 runs, stalls over 5s 65/1067368 loops, longest BTC price gap 1162.7s · checks with no market quote 2565/33208 (book fallback used 11457) · bad close samples 150 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 230/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 230/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 543/879 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 230 tickets at every delay (right 97/230): 5s -308.85 · 10s -314.49 · 20s -300.63 · 30s -214.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5674 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5629 | 65.8% | 65.5% | +0.003 | -0.009 to +0.015 | $+186.05 | NO EDGE |
| Lean (bet the side BTC is on now) | 5637 | 67.9% | 67.7% | +0.002 | -0.010 to +0.014 | $+120.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2792 | 44.5% | 38.1% | +0.064 | +0.047 to +0.080 | $+1783.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1085 | 63.6% | 50.6% | +0.130 | +0.102 to +0.158 | $+1413.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2095 -> **model is sharper**

## 3:30 left (6010 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5950 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+843.27 | PASSES |
| Lean (bet the side BTC is on now) | 5963 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+464.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3402 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1596.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 653 | 63.7% | 51.1% | +0.126 | +0.090 to +0.162 | $+820.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1882 -> **model is sharper**

## 3:00 left (6124 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6037 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1469.86 | PASSES |
| Lean (bet the side BTC is on now) | 6051 | 75.8% | 75.3% | +0.005 | -0.005 to +0.015 | $+291.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3838 | 31.7% | 28.0% | +0.037 | +0.025 to +0.050 | $+1422.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 219 | 84.5% | 72.2% | +0.123 | +0.074 to +0.171 | $+268.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (6524 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6097 | 62.0% | 59.5% | +0.025 | +0.016 to +0.034 | $+1551.85 | PASSES |
| Lean (bet the side BTC is on now) | 6012 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1371.90 | PASSES |
| Edge (model beats the ask by 3c+) | 4882 | 21.8% | 19.8% | +0.020 | +0.011 to +0.030 | $+995.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 188 | 91.5% | 72.7% | +0.188 | +0.148 to +0.229 | $+354.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1285 -> **model is sharper**

## 1:00 left (6454 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4836 | 49.6% | 46.6% | +0.030 | +0.021 to +0.039 | $+1446.81 | PASSES |
| Lean (bet the side BTC is on now) | 4037 | 86.7% | 81.7% | +0.050 | +0.040 to +0.060 | $+2026.65 | PASSES |
| Edge (model beats the ask by 3c+) | 5674 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1663.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6768, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6766, bias $-1.46, sd $35.40 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7489 | 3840 | 55% | 57% |
| 60%-70% | 6847 | 4168 | 65% | 70% |
| 70%-80% | 5462 | 3724 | 75% | 83% |
| 80%-90% | 10977 | 5045 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6754 | 30606 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6802 (6754 with decision logging, v16+)
- Markets with a signal: 1959
- Alerts attempted: 900 · delivered: 881 · delivery failed: 19
- Simulated fills (quote available, size not verified): 230
- Expired alerts: 651 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 799 markets, would have won 551, +774.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 356 markets, would have won 285, +963.13 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 830/881 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7108 · valid comparisons: 6450
- Missing/untrusted: 150 sampling gaps (>6s hole or <20 samples), 470 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.83, typical gap $16.80, worst $559.71
- Coinbase would have named the wrong winner: 143/6450 (2.2%)
- Rounds settling within $10 of the target: 759, wrong winner 132 (17%)
- Rounds settling within $25 of the target: 1860, wrong winner 139 (7%)
- Rounds settling within $50 of the target: 3253, wrong winner 139 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 879 (goal: 300)
- Simulated paper trades: 230 · no-trade (expired/unconfirmed): 649
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 97/230 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -214.99 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 900
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 435/879 | 444 | 0 | +530.98 |
| 10s | 388/879 | 491 | 0 | +415.88 |
| 20s | 325/879 | 554 | 0 | +120.00 |
| 30s | 230/879 | 649 | 0 | -214.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 647 · loops: 1067368 · loops over 5s: 65 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
