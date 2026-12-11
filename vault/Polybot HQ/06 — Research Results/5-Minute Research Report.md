---
polybot_auto: true
updated: 2026-12-11 09:21 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-11 09:21 UTC | 21107 checkpoints logged | 20142 graded | 4292 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4244 settled rounds observed · 641 alerts (632 delivered) · **162 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/4057 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 370
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 4244 rounds -> model sharper
3. **Simulated profit after fees:** -164.66 on 162 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.82 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 162 trades at the live 0.11 coefficient -178.59 · zero fee -76.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 283/632 · 10s 262/632 · 20s 224/632 · 30s 162/632
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 403 runs, stalls over 5s 37/664848 loops, longest BTC price gap 21.8s · checks with no market quote 853/20835 (book fallback used 7826) · bad close samples 86 · undelivered alerts 9 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 162/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 162/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 388/631 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 162 tickets at every delay (right 69/162): 5s -200.27 · 10s -208.06 · 20s -198.73 · 30s -164.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 121, of which right 85/121. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3825 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3787 | 66.1% | 65.4% | +0.006 | -0.008 to +0.021 | $+243.86 | NO EDGE |
| Lean (bet the side BTC is on now) | 3790 | 68.1% | 67.7% | +0.004 | -0.010 to +0.019 | $+163.48 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1929 | 45.1% | 38.1% | +0.070 | +0.050 to +0.090 | $+1347.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 764 | 63.5% | 50.6% | +0.129 | +0.096 to +0.163 | $+986.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2109 -> **model is sharper**

## 3:30 left (4051 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4001 | 66.4% | 64.3% | +0.021 | +0.008 to +0.035 | $+848.47 | PASSES |
| Lean (bet the side BTC is on now) | 4007 | 72.9% | 71.7% | +0.012 | -0.001 to +0.025 | $+480.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2328 | 38.0% | 32.9% | +0.051 | +0.034 to +0.068 | $+1181.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 456 | 63.4% | 51.5% | +0.119 | +0.076 to +0.162 | $+543.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1825 vs market 0.1869 -> **model is sharper**

## 3:00 left (4088 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4019 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1349.34 | PASSES |
| Lean (bet the side BTC is on now) | 4023 | 76.1% | 75.3% | +0.008 | -0.004 to +0.021 | $+327.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2590 | 32.0% | 28.2% | +0.038 | +0.023 to +0.053 | $+984.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 156 | 87.2% | 72.3% | +0.149 | +0.095 to +0.202 | $+231.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1668 -> **model is sharper**

## 2:00 left (4113 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3805 | 61.6% | 59.4% | +0.022 | +0.011 to +0.033 | $+836.62 | PASSES |
| Lean (bet the side BTC is on now) | 3735 | 82.5% | 80.3% | +0.022 | +0.011 to +0.034 | $+837.33 | PASSES |
| Edge (model beats the ask by 3c+) | 3092 | 20.4% | 19.1% | +0.013 | +0.002 to +0.024 | $+402.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 90.1% | 73.0% | +0.171 | +0.112 to +0.230 | $+172.55 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1265 vs market 0.1255 -> **market is sharper**

## 1:00 left (4065 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2990 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+1016.04 | PASSES |
| Lean (bet the side BTC is on now) | 2446 | 86.7% | 81.3% | +0.055 | +0.041 to +0.068 | $+1333.42 | PASSES |
| Edge (model beats the ask by 3c+) | 3587 | 14.5% | 11.7% | +0.028 | +0.020 to +0.037 | $+1020.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0803 vs market 0.0877 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4261, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4260, bias $-3.87, sd $35.57 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4948 | 2510 | 55% | 57% |
| 60%-70% | 4457 | 2703 | 65% | 71% |
| 70%-80% | 3605 | 2422 | 75% | 83% |
| 80%-90% | 7121 | 3201 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4244 | 19962 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4292 (4244 with decision logging, v16+)
- Markets with a signal: 1346
- Alerts attempted: 641 · delivered: 632 · delivery failed: 9
- Simulated fills (quote available, size not verified): 162
- Expired alerts: 470 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 528 markets, would have won 361, +487.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 244 markets, would have won 195, +669.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 585/632 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4427 · valid comparisons: 4057
- Missing/untrusted: 86 sampling gaps (>6s hole or <20 samples), 248 not settled yet, 36 without a published settlement price
- Coinbase minus settlement: bias $-2.88, typical gap $7.99, worst $359.05
- Coinbase would have named the wrong winner: 96/4057 (2.4%)
- Rounds settling within $10 of the target: 417, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1034, wrong winner 96 (9%)
- Rounds settling within $50 of the target: 1850, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 631 (goal: 300)
- Simulated paper trades: 162 · no-trade (expired/unconfirmed): 469
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 69/162 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -164.66 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 641
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 283/631 | 348 | 0 | +305.78 |
| 10s | 262/631 | 369 | 0 | +254.56 |
| 20s | 224/631 | 407 | 0 | +60.97 |
| 30s | 162/631 | 469 | 0 | -164.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 403 · loops: 664848 · loops over 5s: 37 (0.01%)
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
