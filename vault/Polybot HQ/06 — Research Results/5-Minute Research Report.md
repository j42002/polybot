---
polybot_auto: true
updated: 2026-12-20 06:09 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-20 05:59 UTC | 32435 checkpoints logged | 29956 graded | 6594 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6546 settled rounds observed · 867 alerts (851 delivered) · **227 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 140/6250 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 638
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6546 rounds -> model sharper
3. **Simulated profit after fees:** -213.98 on 227 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.50 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 227 trades at the live 0.11 coefficient -233.57 · zero fee -89.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 426/851 · 10s 383/851 · 20s 322/851 · 30s 227/851
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 627 runs, stalls over 5s 61/1034384 loops, longest BTC price gap 1162.7s · checks with no market quote 2369/32163 (book fallback used 11216) · bad close samples 146 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 227/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 227/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 521/850 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 227 tickets at every delay (right 96/227): 5s -300.37 · 10s -306.01 · 20s -299.62 · 30s -213.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 199, of which right 138/199. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5542 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5497 | 65.9% | 65.6% | +0.003 | -0.009 to +0.015 | $+169.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 5505 | 67.9% | 67.8% | +0.001 | -0.011 to +0.013 | $+43.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2715 | 44.0% | 38.0% | +0.060 | +0.044 to +0.077 | $+1635.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1047 | 63.2% | 50.6% | +0.126 | +0.098 to +0.155 | $+1322.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2089 -> **model is sharper**

## 3:30 left (5867 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5808 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+704.24 | PASSES |
| Lean (bet the side BTC is on now) | 5820 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+401.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3325 | 37.2% | 32.6% | +0.046 | +0.031 to +0.060 | $+1521.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 632 | 63.1% | 51.1% | +0.121 | +0.084 to +0.157 | $+763.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1881 -> **model is sharper**

## 3:00 left (5972 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5885 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1455.37 | PASSES |
| Lean (bet the side BTC is on now) | 5899 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+238.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3746 | 31.7% | 27.9% | +0.038 | +0.025 to +0.051 | $+1426.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1683 -> **model is sharper**

## 2:00 left (6320 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5898 | 61.9% | 59.5% | +0.024 | +0.015 to +0.034 | $+1440.09 | PASSES |
| Lean (bet the side BTC is on now) | 5818 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1256.93 | PASSES |
| Edge (model beats the ask by 3c+) | 4739 | 21.7% | 19.6% | +0.021 | +0.012 to +0.030 | $+993.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 179 | 91.1% | 72.6% | +0.184 | +0.142 to +0.227 | $+329.69 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1285 -> **model is sharper**

## 1:00 left (6255 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4668 | 49.5% | 46.5% | +0.030 | +0.021 to +0.039 | $+1404.69 | PASSES |
| Lean (bet the side BTC is on now) | 3891 | 86.6% | 81.7% | +0.049 | +0.039 to +0.060 | $+1922.68 | PASSES |
| Edge (model beats the ask by 3c+) | 5512 | 14.8% | 11.8% | +0.030 | +0.023 to +0.036 | $+1631.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6560, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6558, bias $-1.64, sd $35.22 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7232 | 3717 | 55% | 57% |
| 60%-70% | 6688 | 4060 | 65% | 70% |
| 70%-80% | 5332 | 3630 | 75% | 83% |
| 80%-90% | 10693 | 4910 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6546 | 29776 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6594 (6546 with decision logging, v16+)
- Markets with a signal: 1893
- Alerts attempted: 867 · delivered: 851 · delivery failed: 16
- Simulated fills (quote available, size not verified): 227
- Expired alerts: 624 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 778 markets, would have won 536, +745.45 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 340 markets, would have won 270, +898.20 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 800/851 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6888 · valid comparisons: 6250
- Missing/untrusted: 146 sampling gaps (>6s hole or <20 samples), 454 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.93, typical gap $17.05, worst $559.71
- Coinbase would have named the wrong winner: 140/6250 (2.2%)
- Rounds settling within $10 of the target: 722, wrong winner 129 (18%)
- Rounds settling within $25 of the target: 1768, wrong winner 136 (8%)
- Rounds settling within $50 of the target: 3117, wrong winner 136 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 850 (goal: 300)
- Simulated paper trades: 227 · no-trade (expired/unconfirmed): 623
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/227 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -213.98 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 867
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 426/850 | 424 | 0 | +538.07 |
| 10s | 383/850 | 467 | 0 | +445.07 |
| 20s | 322/850 | 528 | 0 | +121.01 |
| 30s | 227/850 | 623 | 0 | -213.98 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 627 · loops: 1034384 · loops over 5s: 61 (0.01%)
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
