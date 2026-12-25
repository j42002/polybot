---
polybot_auto: true
updated: 2026-12-25 18:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 18:47 UTC | 39534 checkpoints logged | 36134 graded | 8036 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7988 settled rounds observed · 1097 alerts (1072 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7624 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 793
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 7988 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 537/1072 · 10s 469/1072 · 20s 373/1072 · 30s 273/1072
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 766 runs, stalls over 5s 80/1263675 loops, longest BTC price gap 1162.7s · checks with no market quote 3286/39262 (book fallback used 13703) · bad close samples 174 · undelivered alerts 25 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 660/1070 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 263, of which right 179/263. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6615 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6569 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+457.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 6578 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+267.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3253 | 45.3% | 38.7% | +0.067 | +0.051 to +0.082 | $+2174.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1298 | 64.1% | 50.8% | +0.133 | +0.108 to +0.159 | $+1729.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2097 -> **model is sharper**

## 3:30 left (7011 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6950 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1193.02 | PASSES |
| Lean (bet the side BTC is on now) | 6963 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+558.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3970 | 38.2% | 33.2% | +0.051 | +0.037 to +0.064 | $+2007.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 777 | 63.2% | 50.9% | +0.123 | +0.090 to +0.156 | $+956.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (7173 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7080 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1846.15 | PASSES |
| Lean (bet the side BTC is on now) | 7096 | 75.7% | 75.0% | +0.006 | -0.003 to +0.016 | $+457.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4425 | 32.2% | 28.3% | +0.040 | +0.028 to +0.051 | $+1754.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1684 -> **model is sharper**

## 2:00 left (7707 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7229 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1855.28 | PASSES |
| Lean (bet the side BTC is on now) | 7128 | 82.1% | 79.8% | +0.023 | +0.014 to +0.031 | $+1614.79 | PASSES |
| Edge (model beats the ask by 3c+) | 5742 | 22.1% | 19.9% | +0.022 | +0.013 to +0.030 | $+1252.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 216 | 90.7% | 72.4% | +0.184 | +0.145 to +0.223 | $+397.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7628 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5752 | 50.0% | 47.0% | +0.031 | +0.023 to +0.038 | $+1757.94 | PASSES |
| Lean (bet the side BTC is on now) | 4809 | 86.8% | 81.8% | +0.050 | +0.041 to +0.060 | $+2421.06 | PASSES |
| Edge (model beats the ask by 3c+) | 6707 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1921.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8002, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8000, bias $-1.47, sd $33.38 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8842 | 4525 | 55% | 57% |
| 60%-70% | 8023 | 4909 | 65% | 71% |
| 70%-80% | 6389 | 4368 | 75% | 83% |
| 80%-90% | 12869 | 5946 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7988 | 35954 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8036 (7988 with decision logging, v16+)
- Markets with a signal: 2334
- Alerts attempted: 1097 · delivered: 1072 · delivery failed: 25
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 799 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 930 markets, would have won 642, +900.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 408 markets, would have won 327, +1113.87 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 52 markets, would have won 42, +88.74 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1017/1072 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8417 · valid comparisons: 7624
- Missing/untrusted: 174 sampling gaps (>6s hole or <20 samples), 581 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.49, worst $559.71
- Coinbase would have named the wrong winner: 156/7624 (2.0%)
- Rounds settling within $10 of the target: 902, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2246, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3924, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1070 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 797
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1097
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 536/1070 | 534 | 0 | +631.56 |
| 10s | 468/1070 | 602 | 0 | +463.05 |
| 20s | 372/1070 | 698 | 0 | +29.13 |
| 30s | 273/1070 | 797 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 766 · loops: 1263675 · loops over 5s: 80 (0.01%)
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
