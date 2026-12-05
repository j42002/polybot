---
polybot_auto: true
updated: 2026-12-05 08:25 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-05 08:14 UTC | 13235 checkpoints logged | 12753 graded | 2701 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2653 settled rounds observed · 409 alerts (403 delivered) · **117 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2563 valid rounds (3.2%) where Coinbase points at the wrong winner · missing 183
2. **Model vs market accuracy (Brier, lower is better):** model 0.1557 vs market 0.1586 on 2653 rounds -> model sharper
3. **Simulated profit after fees:** -157.26 on 117 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.43 to +0.74
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 117 trades at the live 0.11 coefficient -167.26 · zero fee -94.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 198/403 · 10s 188/403 · 20s 161/403 · 30s 117/403
5. **Max drawdown:** -213.47
6. **Loop health and missing data:** 250 runs, stalls over 5s 20/412436 loops, longest BTC price gap 21.8s · checks with no market quote 386/12963 (book fallback used 5199) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 117/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 117/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 241/403 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 117 tickets at every delay (right 49/117): 5s -168.84 · 10s -174.08 · 20s -163.70 · 30s -157.26. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 81, of which right 56/81. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2430 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2418 | 67.0% | 65.5% | +0.014 | -0.004 to +0.032 | $+343.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 2421 | 67.9% | 67.8% | +0.001 | -0.017 to +0.019 | $+28.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1255 | 45.6% | 39.1% | +0.065 | +0.040 to +0.089 | $+812.55 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 522 | 62.6% | 51.0% | +0.116 | +0.075 to +0.157 | $+606.44 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2107 -> **model is sharper**

## 3:30 left (2576 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2555 | 65.9% | 64.4% | +0.015 | -0.002 to +0.031 | $+376.09 | NO EDGE |
| Lean (bet the side BTC is on now) | 2561 | 72.6% | 71.7% | +0.009 | -0.008 to +0.026 | $+226.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1502 | 37.5% | 33.3% | +0.042 | +0.021 to +0.064 | $+633.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 290 | 59.7% | 50.8% | +0.089 | +0.034 to +0.144 | $+257.95 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1847 vs market 0.1882 -> **model is sharper**

## 3:00 left (2596 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2564 | 67.6% | 64.1% | +0.035 | +0.019 to +0.050 | $+887.40 | PASSES |
| Lean (bet the side BTC is on now) | 2567 | 76.0% | 75.3% | +0.006 | -0.010 to +0.022 | $+160.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1659 | 31.8% | 28.8% | +0.031 | +0.012 to +0.050 | $+509.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 116 | 86.2% | 71.9% | +0.143 | +0.079 to +0.207 | $+166.01 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1663 -> **model is sharper**

## 2:00 left (2594 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2407 | 60.9% | 59.6% | +0.013 | -0.002 to +0.027 | $+303.31 | NO EDGE |
| Lean (bet the side BTC is on now) | 2361 | 81.6% | 80.4% | +0.011 | -0.003 to +0.026 | $+266.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1961 | 20.6% | 19.5% | +0.011 | -0.003 to +0.025 | $+215.65 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 69 | 87.0% | 72.5% | +0.145 | +0.064 to +0.225 | $+99.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1293 vs market 0.1280 -> **market is sharper**

## 1:00 left (2557 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1877 | 49.2% | 46.1% | +0.031 | +0.017 to +0.045 | $+577.87 | PASSES |
| Lean (bet the side BTC is on now) | 1542 | 86.0% | 81.5% | +0.045 | +0.028 to +0.062 | $+694.46 | PASSES |
| Edge (model beats the ask by 3c+) | 2277 | 14.5% | 11.7% | +0.028 | +0.018 to +0.039 | $+639.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0844 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2696, bias $-0.01, sd $0.32 (set BASIS_SD near 0)
- spot at open: n=2695, bias $-4.69, sd $37.24 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3055 | 1556 | 55% | 57% |
| 60%-70% | 2796 | 1689 | 65% | 71% |
| 70%-80% | 2319 | 1541 | 75% | 81% |
| 80%-90% | 4572 | 2021 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2653 | 12573 | 0.1557 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2701 (2653 with decision logging, v16+)
- Markets with a signal: 900
- Alerts attempted: 409 · delivered: 403 · delivery failed: 6
- Simulated fills (quote available, size not verified): 117
- Expired alerts: 286 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 357 markets, would have won 234, +218.42 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 181 markets, would have won 142, +472.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 367/403 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2746 · valid comparisons: 2563
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 122 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.76, typical gap $9.08, worst $359.05
- Coinbase would have named the wrong winner: 81/2563 (3.2%)
- Rounds settling within $10 of the target: 294, wrong winner 75 (26%)
- Rounds settling within $25 of the target: 730, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1267, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 403 (goal: 300)
- Simulated paper trades: 117 · no-trade (expired/unconfirmed): 286
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/117 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -157.26 at $10 a trade · max drawdown: -213.47

## Ticket speed (measured, not assumed)

- Tickets: 409
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1579 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 198/403 | 205 | 0 | +145.66 |
| 10s | 188/403 | 215 | 0 | +117.84 |
| 20s | 161/403 | 242 | 0 | +17.00 |
| 30s | 117/403 | 286 | 0 | -157.26 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 250 · loops: 412436 · loops over 5s: 20 (0.00%)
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
