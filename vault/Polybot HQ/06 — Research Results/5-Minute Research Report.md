---
polybot_auto: true
updated: 2026-12-25 23:44 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 23:32 UTC | 39795 checkpoints logged | 36393 graded | 8089 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8041 settled rounds observed · 1102 alerts (1076 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 158/7674 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 798
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 8041 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 538/1076 · 10s 469/1076 · 20s 373/1076 · 30s 273/1076
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 771 runs, stalls over 5s 81/1271921 loops, longest BTC price gap 1162.7s · checks with no market quote 3287/39523 (book fallback used 13838) · bad close samples 175 · undelivered alerts 26 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 663/1075 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 265, of which right 180/265. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6620 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+482.77 | NO EDGE |
| Lean (bet the side BTC is on now) | 6629 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+291.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3277 | 45.3% | 38.7% | +0.067 | +0.051 to +0.082 | $+2184.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1305 | 64.1% | 50.8% | +0.133 | +0.107 to +0.158 | $+1733.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2098 -> **model is sharper**

## 3:30 left (7064 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7003 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1192.13 | PASSES |
| Lean (bet the side BTC is on now) | 7016 | 72.6% | 71.8% | +0.008 | -0.002 to +0.019 | $+591.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3995 | 38.3% | 33.2% | +0.051 | +0.038 to +0.064 | $+2039.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 787 | 63.2% | 50.8% | +0.123 | +0.091 to +0.156 | $+970.99 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1885 -> **model is sharper**

## 3:00 left (7226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7133 | 66.2% | 63.5% | +0.026 | +0.017 to +0.036 | $+1859.90 | PASSES |
| Lean (bet the side BTC is on now) | 7149 | 75.7% | 75.0% | +0.007 | -0.003 to +0.016 | $+469.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4461 | 32.2% | 28.3% | +0.039 | +0.028 to +0.051 | $+1759.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 258 | 85.7% | 72.2% | +0.135 | +0.092 to +0.178 | $+347.48 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1684 -> **model is sharper**

## 2:00 left (7758 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7277 | 62.0% | 59.4% | +0.026 | +0.018 to +0.034 | $+1895.34 | PASSES |
| Lean (bet the side BTC is on now) | 7175 | 82.1% | 79.8% | +0.022 | +0.014 to +0.031 | $+1609.57 | PASSES |
| Edge (model beats the ask by 3c+) | 5782 | 22.1% | 20.0% | +0.022 | +0.013 to +0.030 | $+1260.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 220 | 90.9% | 72.3% | +0.186 | +0.147 to +0.225 | $+409.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1296 -> **model is sharper**

## 1:00 left (7679 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5791 | 50.0% | 47.0% | +0.031 | +0.023 to +0.038 | $+1771.76 | PASSES |
| Lean (bet the side BTC is on now) | 4840 | 86.8% | 81.8% | +0.051 | +0.041 to +0.060 | $+2457.07 | PASSES |
| Edge (model beats the ask by 3c+) | 6753 | 14.7% | 11.9% | +0.028 | +0.022 to +0.035 | $+1918.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8055, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8053, bias $-1.46, sd $33.30 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8911 | 4558 | 55% | 57% |
| 60%-70% | 8084 | 4944 | 65% | 71% |
| 70%-80% | 6438 | 4399 | 75% | 83% |
| 80%-90% | 12949 | 5982 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8041 | 36213 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8089 (8041 with decision logging, v16+)
- Markets with a signal: 2357
- Alerts attempted: 1102 · delivered: 1076 · delivery failed: 26
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 803 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 939 markets, would have won 648, +909.40 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 416 markets, would have won 334, +1139.91 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1021/1076 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8472 · valid comparisons: 7674
- Missing/untrusted: 175 sampling gaps (>6s hole or <20 samples), 585 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.44, worst $559.71
- Coinbase would have named the wrong winner: 158/7674 (2.1%)
- Rounds settling within $10 of the target: 910, wrong winner 147 (16%)
- Rounds settling within $25 of the target: 2265, wrong winner 154 (7%)
- Rounds settling within $50 of the target: 3955, wrong winner 154 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1075 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 802
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1102
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 538/1075 | 537 | 0 | +627.35 |
| 10s | 469/1075 | 606 | 0 | +452.55 |
| 20s | 373/1075 | 702 | 0 | +18.68 |
| 30s | 273/1075 | 802 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 771 · loops: 1271921 · loops over 5s: 81 (0.01%)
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
