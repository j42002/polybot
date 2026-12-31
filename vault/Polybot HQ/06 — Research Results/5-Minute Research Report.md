---
polybot_auto: true
updated: 2026-12-31 23:05 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-31 23:05 UTC | 47520 checkpoints logged | 41833 graded | 9648 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9600 settled rounds observed · 1243 alerts (1208 delivered) · **310 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 185/9170 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 949
2. **Model vs market accuracy (Brier, lower is better):** model 0.1531 vs market 0.1569 on 9600 rounds -> model sharper
3. **Simulated profit after fees:** -346.10 on 310 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.44 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 310 trades at the live 0.11 coefficient -372.45 · zero fee -179.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 625/1208 · 10s 547/1208 · 20s 416/1208 · 30s 310/1208
5. **Max drawdown:** -394.23
6. **Loop health and missing data:** 921 runs, stalls over 5s 97/1519368 loops, longest BTC price gap 1162.7s · checks with no market quote 5574/47248 (book fallback used 15019) · bad close samples 200 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 310/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 310/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 736/1207 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 310 tickets at every delay (right 129/310): 5s -437.75 · 10s -446.19 · 20s -433.99 · 30s -346.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 315, of which right 211/315. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7409 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7361 | 66.1% | 65.3% | +0.007 | -0.003 to +0.018 | $+531.46 | NO EDGE |
| Lean (bet the side BTC is on now) | 7372 | 68.0% | 67.6% | +0.004 | -0.006 to +0.015 | $+304.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3617 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2368.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1438 | 64.1% | 50.7% | +0.134 | +0.110 to +0.158 | $+1924.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (7924 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7860 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1218.40 | PASSES |
| Lean (bet the side BTC is on now) | 7875 | 72.5% | 71.7% | +0.008 | -0.002 to +0.017 | $+605.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4447 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2152.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 903 | 62.3% | 51.0% | +0.114 | +0.083 to +0.145 | $+1027.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8172 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8072 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1935.35 | PASSES |
| Lean (bet the side BTC is on now) | 8086 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+655.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5030 | 32.3% | 28.5% | +0.039 | +0.028 to +0.050 | $+1946.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 290 | 85.5% | 72.2% | +0.133 | +0.093 to +0.174 | $+386.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1685 -> **model is sharper**

## 2:00 left (9150 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8581 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2130.00 | PASSES |
| Lean (bet the side BTC is on now) | 8457 | 81.7% | 79.6% | +0.020 | +0.013 to +0.028 | $+1727.89 | PASSES |
| Edge (model beats the ask by 3c+) | 6829 | 22.6% | 20.1% | +0.025 | +0.017 to +0.032 | $+1677.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 272 | 90.8% | 72.2% | +0.187 | +0.152 to +0.221 | $+507.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1310 -> **model is sharper**

## 1:00 left (9178 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6945 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2211.59 | PASSES |
| Lean (bet the side BTC is on now) | 5823 | 86.6% | 81.4% | +0.051 | +0.043 to +0.060 | $+2993.76 | PASSES |
| Edge (model beats the ask by 3c+) | 8087 | 14.7% | 11.9% | +0.028 | +0.022 to +0.033 | $+2254.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9614, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9612, bias $-1.37, sd $31.15 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10170 | 5253 | 55% | 57% |
| 60%-70% | 9208 | 5663 | 65% | 71% |
| 70%-80% | 7426 | 5125 | 75% | 83% |
| 80%-90% | 15018 | 7053 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9600 | 41653 | 0.1531 | 0.1569 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9648 (9600 with decision logging, v16+)
- Markets with a signal: 2662
- Alerts attempted: 1243 · delivered: 1208 · delivery failed: 35
- Simulated fills (quote available, size not verified): 310
- Expired alerts: 898 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1075 markets, would have won 749, +1083.87 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 455 markets, would have won 367, +1247.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1150/1208 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10119 · valid comparisons: 9170
- Missing/untrusted: 200 sampling gaps (>6s hole or <20 samples), 711 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.19, worst $559.71
- Coinbase would have named the wrong winner: 185/9170 (2.0%)
- Rounds settling within $10 of the target: 1193, wrong winner 174 (15%)
- Rounds settling within $25 of the target: 2843, wrong winner 181 (6%)
- Rounds settling within $50 of the target: 4912, wrong winner 181 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1207 (goal: 300)
- Simulated paper trades: 310 · no-trade (expired/unconfirmed): 897
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/310 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -346.10 at $10 a trade · max drawdown: -394.23

## Ticket speed (measured, not assumed)

- Tickets: 1243
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 625/1207 | 582 | 0 | +666.44 |
| 10s | 547/1207 | 660 | 0 | +491.61 |
| 20s | 416/1207 | 791 | 0 | +3.17 |
| 30s | 310/1207 | 897 | 0 | -346.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 921 · loops: 1519368 · loops over 5s: 97 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
