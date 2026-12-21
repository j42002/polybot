---
polybot_auto: true
updated: 2026-12-21 00:43 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 00:04 UTC | 33427 checkpoints logged | 30735 graded | 6791 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6743 settled rounds observed · 898 alerts (879 delivered) · **230 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 143/6440 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 657
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1572 on 6743 rounds -> model sharper
3. **Simulated profit after fees:** -214.99 on 230 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 230 trades at the live 0.11 coefficient -234.79 · zero fee -89.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 435/879 · 10s 388/879 · 20s 325/879 · 30s 230/879
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 646 runs, stalls over 5s 65/1065718 loops, longest BTC price gap 1162.7s · checks with no market quote 2565/33155 (book fallback used 11447) · bad close samples 149 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 230/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 230/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 541/877 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 230 tickets at every delay (right 97/230): 5s -308.85 · 10s -314.49 · 20s -300.63 · 30s -214.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5664 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5619 | 65.8% | 65.5% | +0.003 | -0.009 to +0.015 | $+190.94 | NO EDGE |
| Lean (bet the side BTC is on now) | 5627 | 67.9% | 67.7% | +0.002 | -0.010 to +0.014 | $+134.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2785 | 44.4% | 38.1% | +0.063 | +0.046 to +0.080 | $+1754.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1081 | 63.6% | 50.6% | +0.130 | +0.102 to +0.158 | $+1404.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2093 -> **model is sharper**

## 3:30 left (6000 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5940 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+831.44 | PASSES |
| Lean (bet the side BTC is on now) | 5953 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+489.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3398 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1599.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 653 | 63.7% | 51.1% | +0.126 | +0.090 to +0.162 | $+820.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1881 -> **model is sharper**

## 3:00 left (6113 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6026 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1470.79 | PASSES |
| Lean (bet the side BTC is on now) | 6040 | 75.8% | 75.3% | +0.005 | -0.005 to +0.016 | $+318.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3831 | 31.7% | 28.0% | +0.037 | +0.025 to +0.050 | $+1429.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 219 | 84.5% | 72.2% | +0.123 | +0.074 to +0.171 | $+268.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1681 -> **model is sharper**

## 2:00 left (6514 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6088 | 62.0% | 59.5% | +0.025 | +0.016 to +0.034 | $+1543.86 | PASSES |
| Lean (bet the side BTC is on now) | 6003 | 82.3% | 80.0% | +0.023 | +0.014 to +0.032 | $+1360.50 | PASSES |
| Edge (model beats the ask by 3c+) | 4874 | 21.7% | 19.7% | +0.020 | +0.011 to +0.030 | $+990.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 91.4% | 72.7% | +0.188 | +0.147 to +0.229 | $+351.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1281 vs market 0.1284 -> **model is sharper**

## 1:00 left (6444 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4828 | 49.6% | 46.6% | +0.030 | +0.021 to +0.039 | $+1444.12 | PASSES |
| Lean (bet the side BTC is on now) | 4029 | 86.7% | 81.7% | +0.050 | +0.040 to +0.060 | $+2018.96 | PASSES |
| Edge (model beats the ask by 3c+) | 5666 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1658.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6757, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6755, bias $-1.45, sd $35.42 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7465 | 3832 | 55% | 57% |
| 60%-70% | 6838 | 4160 | 65% | 70% |
| 70%-80% | 5454 | 3718 | 75% | 83% |
| 80%-90% | 10967 | 5040 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6743 | 30555 | 0.1537 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6791 (6743 with decision logging, v16+)
- Markets with a signal: 1955
- Alerts attempted: 898 · delivered: 879 · delivery failed: 19
- Simulated fills (quote available, size not verified): 230
- Expired alerts: 649 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 797 markets, would have won 550, +776.39 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 355 markets, would have won 284, +956.85 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 38 markets, would have won 28, +40.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 828/879 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7097 · valid comparisons: 6440
- Missing/untrusted: 149 sampling gaps (>6s hole or <20 samples), 470 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.83, typical gap $16.81, worst $559.71
- Coinbase would have named the wrong winner: 143/6440 (2.2%)
- Rounds settling within $10 of the target: 757, wrong winner 132 (17%)
- Rounds settling within $25 of the target: 1854, wrong winner 139 (7%)
- Rounds settling within $50 of the target: 3246, wrong winner 139 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 877 (goal: 300)
- Simulated paper trades: 230 · no-trade (expired/unconfirmed): 647
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 97/230 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -214.99 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 898
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 435/877 | 442 | 0 | +530.98 |
| 10s | 388/877 | 489 | 0 | +415.88 |
| 20s | 325/877 | 552 | 0 | +120.00 |
| 30s | 230/877 | 647 | 0 | -214.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 646 · loops: 1065718 · loops over 5s: 65 (0.01%)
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
