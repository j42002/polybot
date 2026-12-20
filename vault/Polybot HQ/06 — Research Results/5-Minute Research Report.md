---
polybot_auto: true
updated: 2026-12-20 13:36 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-20 13:36 UTC | 32851 checkpoints logged | 30240 graded | 6676 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6628 settled rounds observed · 877 alerts (859 delivered) · **227 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6330 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 646
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6628 rounds -> model sharper
3. **Simulated profit after fees:** -213.98 on 227 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.50 to +0.61
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 227 trades at the live 0.11 coefficient -233.57 · zero fee -89.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 429/859 · 10s 384/859 · 20s 322/859 · 30s 227/859
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 635 runs, stalls over 5s 63/1047575 loops, longest BTC price gap 1162.7s · checks with no market quote 2500/32579 (book fallback used 11270) · bad close samples 148 · undelivered alerts 18 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 227/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 227/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 527/858 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 227 tickets at every delay (right 96/227): 5s -300.37 · 10s -306.01 · 20s -299.62 · 30s -213.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 202, of which right 140/202. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5576 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5531 | 65.9% | 65.5% | +0.003 | -0.009 to +0.015 | $+188.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 5539 | 67.9% | 67.8% | +0.001 | -0.011 to +0.014 | $+81.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2732 | 44.1% | 38.0% | +0.061 | +0.045 to +0.078 | $+1676.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1052 | 63.2% | 50.6% | +0.126 | +0.098 to +0.155 | $+1328.62 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2093 -> **model is sharper**

## 3:30 left (5907 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5847 | 65.8% | 64.6% | +0.013 | +0.002 to +0.024 | $+736.15 | PASSES |
| Lean (bet the side BTC is on now) | 5860 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+416.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3344 | 37.4% | 32.7% | +0.046 | +0.032 to +0.061 | $+1551.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 639 | 63.4% | 51.1% | +0.122 | +0.086 to +0.159 | $+782.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1883 -> **model is sharper**

## 3:00 left (6020 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5933 | 66.1% | 63.7% | +0.024 | +0.014 to +0.034 | $+1426.14 | PASSES |
| Lean (bet the side BTC is on now) | 5947 | 75.7% | 75.4% | +0.004 | -0.007 to +0.014 | $+213.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3774 | 31.6% | 27.9% | +0.037 | +0.025 to +0.050 | $+1405.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 217 | 84.3% | 72.2% | +0.121 | +0.072 to +0.170 | $+263.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (6402 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5978 | 62.0% | 59.4% | +0.025 | +0.016 to +0.034 | $+1503.94 | PASSES |
| Lean (bet the side BTC is on now) | 5895 | 82.3% | 80.0% | +0.022 | +0.013 to +0.032 | $+1311.53 | PASSES |
| Edge (model beats the ask by 3c+) | 4791 | 21.7% | 19.7% | +0.021 | +0.012 to +0.030 | $+1005.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 182 | 91.2% | 72.6% | +0.186 | +0.144 to +0.228 | $+339.06 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1288 -> **model is sharper**

## 1:00 left (6335 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4737 | 49.6% | 46.6% | +0.031 | +0.022 to +0.039 | $+1447.93 | PASSES |
| Lean (bet the side BTC is on now) | 3950 | 86.7% | 81.7% | +0.050 | +0.040 to +0.060 | $+1967.96 | PASSES |
| Edge (model beats the ask by 3c+) | 5578 | 14.8% | 11.9% | +0.030 | +0.023 to +0.036 | $+1648.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0821 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6642, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6640, bias $-1.52, sd $35.67 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7305 | 3757 | 55% | 57% |
| 60%-70% | 6749 | 4100 | 65% | 70% |
| 70%-80% | 5371 | 3661 | 75% | 83% |
| 80%-90% | 10804 | 4966 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6628 | 30060 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6676 (6628 with decision logging, v16+)
- Markets with a signal: 1908
- Alerts attempted: 877 · delivered: 859 · delivery failed: 18
- Simulated fills (quote available, size not verified): 227
- Expired alerts: 632 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 781 markets, would have won 538, +747.20 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 342 markets, would have won 272, +906.46 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 808/859 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6976 · valid comparisons: 6330
- Missing/untrusted: 148 sampling gaps (>6s hole or <20 samples), 460 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.88, typical gap $16.95, worst $559.71
- Coinbase would have named the wrong winner: 141/6330 (2.2%)
- Rounds settling within $10 of the target: 740, wrong winner 130 (18%)
- Rounds settling within $25 of the target: 1809, wrong winner 137 (8%)
- Rounds settling within $50 of the target: 3177, wrong winner 137 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 858 (goal: 300)
- Simulated paper trades: 227 · no-trade (expired/unconfirmed): 631
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/227 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -213.98 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 877
- Coinbase trade -> we received it: median 995 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 429/858 | 429 | 0 | +543.95 |
| 10s | 384/858 | 474 | 0 | +434.78 |
| 20s | 322/858 | 536 | 0 | +121.01 |
| 30s | 227/858 | 631 | 0 | -213.98 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 635 · loops: 1047575 · loops over 5s: 63 (0.01%)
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
