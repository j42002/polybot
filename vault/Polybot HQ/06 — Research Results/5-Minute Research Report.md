---
polybot_auto: true
updated: 2026-12-10 18:11 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-10 18:10 UTC | 20275 checkpoints logged | 19517 graded | 4130 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4082 settled rounds observed · 621 alerts (613 delivered) · **157 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3900 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 351
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1581 on 4082 rounds -> model sharper
3. **Simulated profit after fees:** -177.44 on 157 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 157 trades at the live 0.11 coefficient -190.95 · zero fee -92.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 273/613 · 10s 253/613 · 20s 216/613 · 30s 157/613
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 387 runs, stalls over 5s 33/638457 loops, longest BTC price gap 21.8s · checks with no market quote 644/20003 (book fallback used 7629) · bad close samples 81 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 157/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 157/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 375/612 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 157 tickets at every delay (right 66/157): 5s -216.50 · 10s -224.29 · 20s -211.61 · 30s -177.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3728 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3691 | 66.2% | 65.4% | +0.008 | -0.007 to +0.023 | $+294.36 | NO EDGE |
| Lean (bet the side BTC is on now) | 3694 | 68.0% | 67.6% | +0.004 | -0.011 to +0.019 | $+145.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1877 | 44.8% | 38.2% | +0.066 | +0.046 to +0.086 | $+1237.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 747 | 63.2% | 50.6% | +0.126 | +0.092 to +0.160 | $+942.75 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2107 -> **model is sharper**

## 3:30 left (3943 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3895 | 66.5% | 64.3% | +0.022 | +0.008 to +0.035 | $+838.96 | PASSES |
| Lean (bet the side BTC is on now) | 3901 | 72.9% | 71.7% | +0.011 | -0.002 to +0.025 | $+439.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2266 | 38.0% | 32.9% | +0.051 | +0.033 to +0.068 | $+1150.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 436 | 63.3% | 51.4% | +0.119 | +0.075 to +0.163 | $+517.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1871 -> **model is sharper**

## 3:00 left (3967 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3900 | 66.9% | 63.6% | +0.033 | +0.020 to +0.046 | $+1282.54 | PASSES |
| Lean (bet the side BTC is on now) | 3904 | 76.1% | 75.3% | +0.008 | -0.005 to +0.020 | $+295.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2523 | 31.9% | 28.2% | +0.038 | +0.023 to +0.053 | $+957.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1669 -> **model is sharper**

## 2:00 left (3968 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3666 | 61.5% | 59.3% | +0.022 | +0.011 to +0.034 | $+822.46 | PASSES |
| Lean (bet the side BTC is on now) | 3598 | 82.3% | 80.2% | +0.020 | +0.009 to +0.032 | $+736.64 | PASSES |
| Edge (model beats the ask by 3c+) | 2988 | 20.4% | 19.1% | +0.013 | +0.002 to +0.025 | $+396.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1272 vs market 0.1262 -> **market is sharper**

## 1:00 left (3911 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2877 | 49.3% | 45.9% | +0.034 | +0.023 to +0.045 | $+987.44 | PASSES |
| Lean (bet the side BTC is on now) | 2356 | 86.5% | 81.2% | +0.053 | +0.040 to +0.067 | $+1259.90 | PASSES |
| Edge (model beats the ask by 3c+) | 3452 | 14.7% | 11.7% | +0.029 | +0.021 to +0.038 | $+1007.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4099, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4098, bias $-4.00, sd $36.02 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4813 | 2438 | 55% | 57% |
| 60%-70% | 4336 | 2621 | 65% | 71% |
| 70%-80% | 3496 | 2344 | 75% | 83% |
| 80%-90% | 6861 | 3071 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4082 | 19337 | 0.1542 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4130 (4082 with decision logging, v16+)
- Markets with a signal: 1305
- Alerts attempted: 621 · delivered: 613 · delivery failed: 8
- Simulated fills (quote available, size not verified): 157
- Expired alerts: 456 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 513 markets, would have won 352, +483.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 238 markets, would have won 189, +641.15 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 566/613 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4251 · valid comparisons: 3900
- Missing/untrusted: 81 sampling gaps (>6s hole or <20 samples), 238 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.10, typical gap $8.05, worst $359.05
- Coinbase would have named the wrong winner: 96/3900 (2.5%)
- Rounds settling within $10 of the target: 404, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 994, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1771, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 612 (goal: 300)
- Simulated paper trades: 157 · no-trade (expired/unconfirmed): 455
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 66/157 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -177.44 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 621
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1608 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 273/612 | 339 | 0 | +266.60 |
| 10s | 253/612 | 359 | 0 | +205.05 |
| 20s | 216/612 | 396 | 0 | +20.83 |
| 30s | 157/612 | 455 | 0 | -177.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 387 · loops: 638457 · loops over 5s: 33 (0.01%)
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
