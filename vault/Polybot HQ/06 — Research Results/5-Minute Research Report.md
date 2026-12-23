---
polybot_auto: true
updated: 2026-12-23 20:20 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 20:08 UTC | 37083 checkpoints logged | 33819 graded | 7535 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7487 settled rounds observed · 1000 alerts (981 delivered) · **254 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 151/7150 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 728
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7487 rounds -> model sharper
3. **Simulated profit after fees:** -300.44 on 254 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.64 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 254 trades at the live 0.11 coefficient -322.23 · zero fee -162.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 487/981 · 10s 424/981 · 20s 351/981 · 30s 254/981
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 717 runs, stalls over 5s 68/1182858 loops, longest BTC price gap 1162.7s · checks with no market quote 3152/36811 (book fallback used 12591) · bad close samples 163 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 254/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 254/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 599/980 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 254 tickets at every delay (right 105/254): 5s -400.49 · 10s -406.89 · 20s -388.39 · 30s -300.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6177 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6131 | 66.0% | 65.4% | +0.006 | -0.005 to +0.018 | $+387.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 6140 | 67.9% | 67.6% | +0.003 | -0.009 to +0.014 | $+172.50 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3029 | 45.1% | 38.5% | +0.066 | +0.050 to +0.082 | $+2001.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1199 | 63.5% | 50.7% | +0.128 | +0.101 to +0.155 | $+1534.77 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6552 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6491 | 65.8% | 64.3% | +0.015 | +0.005 to +0.026 | $+993.68 | PASSES |
| Lean (bet the side BTC is on now) | 6504 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+477.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3700 | 37.9% | 33.0% | +0.049 | +0.035 to +0.062 | $+1798.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 716 | 62.8% | 50.9% | +0.119 | +0.085 to +0.154 | $+854.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1886 -> **model is sharper**

## 3:00 left (6704 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6613 | 66.2% | 63.6% | +0.027 | +0.017 to +0.036 | $+1764.70 | PASSES |
| Lean (bet the side BTC is on now) | 6629 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+429.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4166 | 32.2% | 28.3% | +0.038 | +0.026 to +0.050 | $+1592.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 244 | 85.2% | 72.2% | +0.130 | +0.085 to +0.175 | $+318.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7231 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6776 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1733.18 | PASSES |
| Lean (bet the side BTC is on now) | 6684 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1561.89 | PASSES |
| Edge (model beats the ask by 3c+) | 5395 | 22.0% | 20.0% | +0.020 | +0.011 to +0.029 | $+1088.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 210 | 91.4% | 72.5% | +0.189 | +0.151 to +0.228 | $+397.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1294 -> **model is sharper**

## 1:00 left (7155 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5383 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1657.50 | PASSES |
| Lean (bet the side BTC is on now) | 4502 | 86.7% | 81.6% | +0.051 | +0.042 to +0.061 | $+2304.19 | PASSES |
| Edge (model beats the ask by 3c+) | 6286 | 14.9% | 12.0% | +0.029 | +0.023 to +0.035 | $+1830.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7501, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7499, bias $-1.47, sd $34.10 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8242 | 4226 | 55% | 57% |
| 60%-70% | 7519 | 4603 | 65% | 71% |
| 70%-80% | 6004 | 4110 | 75% | 83% |
| 80%-90% | 12043 | 5564 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7487 | 33639 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7535 (7487 with decision logging, v16+)
- Markets with a signal: 2168
- Alerts attempted: 1000 · delivered: 981 · delivery failed: 19
- Simulated fills (quote available, size not verified): 254
- Expired alerts: 727 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 880 markets, would have won 607, +832.81 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 387 markets, would have won 311, +1056.93 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 929/981 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7878 · valid comparisons: 7150
- Missing/untrusted: 163 sampling gaps (>6s hole or <20 samples), 527 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.97, worst $559.71
- Coinbase would have named the wrong winner: 151/7150 (2.1%)
- Rounds settling within $10 of the target: 854, wrong winner 140 (16%)
- Rounds settling within $25 of the target: 2099, wrong winner 147 (7%)
- Rounds settling within $50 of the target: 3670, wrong winner 147 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 980 (goal: 300)
- Simulated paper trades: 254 · no-trade (expired/unconfirmed): 726
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/254 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -300.44 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 1000
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1626 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 487/980 | 493 | 0 | +489.74 |
| 10s | 424/980 | 556 | 0 | +343.23 |
| 20s | 351/980 | 629 | 0 | +29.42 |
| 30s | 254/980 | 726 | 0 | -300.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 717 · loops: 1182858 · loops over 5s: 68 (0.01%)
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
