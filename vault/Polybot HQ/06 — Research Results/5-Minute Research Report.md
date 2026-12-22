---
polybot_auto: true
updated: 2026-12-22 07:12 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 07:03 UTC | 35055 checkpoints logged | 32248 graded | 7128 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7080 settled rounds observed · 954 alerts (935 delivered) · **246 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6757 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 692
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1577 on 7080 rounds -> model sharper
3. **Simulated profit after fees:** -294.81 on 246 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.68 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 246 trades at the live 0.11 coefficient -315.87 · zero fee -161.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 465/935 · 10s 408/935 · 20s 342/935 · 30s 246/935
5. **Max drawdown:** -342.94
6. **Loop health and missing data:** 678 runs, stalls over 5s 66/1118513 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34783 (book fallback used 12035) · bad close samples 156 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 246/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 246/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 572/934 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 246 tickets at every delay (right 102/246): 5s -389.78 · 10s -396.64 · 20s -382.76 · 30s -294.81. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 219, of which right 148/219. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5945 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5899 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+308.09 | NO EDGE |
| Lean (bet the side BTC is on now) | 5908 | 68.0% | 67.6% | +0.003 | -0.008 to +0.015 | $+204.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2928 | 45.0% | 38.4% | +0.066 | +0.050 to +0.082 | $+1936.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1149 | 63.7% | 50.7% | +0.130 | +0.103 to +0.158 | $+1498.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6290 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6230 | 65.9% | 64.4% | +0.015 | +0.004 to +0.025 | $+916.66 | PASSES |
| Lean (bet the side BTC is on now) | 6243 | 72.7% | 71.8% | +0.008 | -0.003 to +0.019 | $+508.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3562 | 37.6% | 32.9% | +0.046 | +0.033 to +0.060 | $+1653.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 688 | 62.8% | 51.0% | +0.118 | +0.083 to +0.153 | $+810.55 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1883 -> **model is sharper**

## 3:00 left (6410 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6322 | 66.1% | 63.6% | +0.025 | +0.014 to +0.035 | $+1549.79 | PASSES |
| Lean (bet the side BTC is on now) | 6337 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+367.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4000 | 31.9% | 28.2% | +0.038 | +0.025 to +0.050 | $+1507.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 230 | 84.3% | 72.3% | +0.120 | +0.073 to +0.168 | $+276.82 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (6839 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6398 | 62.0% | 59.5% | +0.025 | +0.016 to +0.034 | $+1615.64 | PASSES |
| Lean (bet the side BTC is on now) | 6312 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1433.88 | PASSES |
| Edge (model beats the ask by 3c+) | 5109 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1039.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 199 | 91.0% | 72.5% | +0.185 | +0.144 to +0.225 | $+367.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1293 -> **model is sharper**

## 1:00 left (6764 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5078 | 49.7% | 46.5% | +0.032 | +0.023 to +0.040 | $+1601.25 | PASSES |
| Lean (bet the side BTC is on now) | 4239 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2116.76 | PASSES |
| Edge (model beats the ask by 3c+) | 5951 | 15.0% | 11.9% | +0.031 | +0.024 to +0.037 | $+1821.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7094, bias $-0.01, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7092, bias $-1.44, sd $34.76 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7864 | 4025 | 55% | 57% |
| 60%-70% | 7180 | 4380 | 65% | 70% |
| 70%-80% | 5734 | 3915 | 75% | 83% |
| 80%-90% | 11459 | 5278 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7080 | 32068 | 0.1539 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7128 (7080 with decision logging, v16+)
- Markets with a signal: 2072
- Alerts attempted: 954 · delivered: 935 · delivery failed: 19
- Simulated fills (quote available, size not verified): 246
- Expired alerts: 689 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 839 markets, would have won 577, +790.98 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 374 markets, would have won 299, +1003.77 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 883/935 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7449 · valid comparisons: 6757
- Missing/untrusted: 156 sampling gaps (>6s hole or <20 samples), 498 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $16.42, worst $559.71
- Coinbase would have named the wrong winner: 146/6757 (2.2%)
- Rounds settling within $10 of the target: 801, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1969, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3442, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 934 (goal: 300)
- Simulated paper trades: 246 · no-trade (expired/unconfirmed): 688
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/246 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -294.81 at $10 a trade · max drawdown: -342.94

## Ticket speed (measured, not assumed)

- Tickets: 954
- Coinbase trade -> we received it: median 998 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 465/934 | 469 | 0 | +441.77 |
| 10s | 408/934 | 526 | 0 | +331.18 |
| 20s | 342/934 | 592 | 0 | +45.62 |
| 30s | 246/934 | 688 | 0 | -294.81 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 678 · loops: 1118513 · loops over 5s: 66 (0.01%)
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
