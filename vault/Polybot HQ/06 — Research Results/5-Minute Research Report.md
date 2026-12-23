---
polybot_auto: true
updated: 2026-12-23 19:17 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 19:11 UTC | 37030 checkpoints logged | 33769 graded | 7524 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7476 settled rounds observed · 997 alerts (978 delivered) · **254 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 151/7139 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 728
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7476 rounds -> model sharper
3. **Simulated profit after fees:** -300.44 on 254 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.64 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 254 trades at the live 0.11 coefficient -322.23 · zero fee -162.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 487/978 · 10s 424/978 · 20s 351/978 · 30s 254/978
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 716 runs, stalls over 5s 68/1181209 loops, longest BTC price gap 1162.7s · checks with no market quote 3147/36758 (book fallback used 12563) · bad close samples 163 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 254/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 254/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 596/977 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 254 tickets at every delay (right 105/254): 5s -400.49 · 10s -406.89 · 20s -388.39 · 30s -300.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6169 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6123 | 66.0% | 65.4% | +0.006 | -0.006 to +0.017 | $+361.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 6132 | 67.8% | 67.6% | +0.003 | -0.009 to +0.014 | $+159.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3024 | 45.0% | 38.4% | +0.066 | +0.050 to +0.081 | $+1982.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1195 | 63.3% | 50.7% | +0.127 | +0.100 to +0.153 | $+1512.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6542 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6481 | 65.8% | 64.3% | +0.015 | +0.005 to +0.026 | $+994.25 | PASSES |
| Lean (bet the side BTC is on now) | 6494 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+469.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3696 | 37.9% | 33.0% | +0.049 | +0.035 to +0.062 | $+1799.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 715 | 62.9% | 50.9% | +0.120 | +0.086 to +0.154 | $+858.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1886 -> **model is sharper**

## 3:00 left (6694 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6603 | 66.2% | 63.6% | +0.027 | +0.017 to +0.037 | $+1764.64 | PASSES |
| Lean (bet the side BTC is on now) | 6619 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+429.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4160 | 32.2% | 28.3% | +0.038 | +0.026 to +0.050 | $+1596.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 243 | 85.2% | 72.2% | +0.129 | +0.084 to +0.174 | $+314.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7220 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6765 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1729.88 | PASSES |
| Lean (bet the side BTC is on now) | 6673 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1556.16 | PASSES |
| Edge (model beats the ask by 3c+) | 5390 | 22.0% | 20.0% | +0.020 | +0.011 to +0.029 | $+1083.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 209 | 91.4% | 72.5% | +0.189 | +0.150 to +0.228 | $+395.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1294 -> **model is sharper**

## 1:00 left (7144 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5375 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1652.89 | PASSES |
| Lean (bet the side BTC is on now) | 4494 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2297.85 | PASSES |
| Edge (model beats the ask by 3c+) | 6276 | 14.9% | 12.0% | +0.029 | +0.023 to +0.036 | $+1834.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7490, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7488, bias $-1.47, sd $34.13 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8228 | 4218 | 55% | 57% |
| 60%-70% | 7506 | 4597 | 65% | 71% |
| 70%-80% | 5997 | 4104 | 75% | 83% |
| 80%-90% | 12027 | 5557 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7476 | 33589 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7524 (7476 with decision logging, v16+)
- Markets with a signal: 2162
- Alerts attempted: 997 · delivered: 978 · delivery failed: 19
- Simulated fills (quote available, size not verified): 254
- Expired alerts: 724 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 878 markets, would have won 605, +826.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 385 markets, would have won 310, +1055.98 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 926/978 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7867 · valid comparisons: 7139
- Missing/untrusted: 163 sampling gaps (>6s hole or <20 samples), 527 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $15.99, worst $559.71
- Coinbase would have named the wrong winner: 151/7139 (2.1%)
- Rounds settling within $10 of the target: 852, wrong winner 140 (16%)
- Rounds settling within $25 of the target: 2096, wrong winner 147 (7%)
- Rounds settling within $50 of the target: 3660, wrong winner 147 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 977 (goal: 300)
- Simulated paper trades: 254 · no-trade (expired/unconfirmed): 723
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/254 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -300.44 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 997
- Coinbase trade -> we received it: median 1001 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 487/977 | 490 | 0 | +489.74 |
| 10s | 424/977 | 553 | 0 | +343.23 |
| 20s | 351/977 | 626 | 0 | +29.42 |
| 30s | 254/977 | 723 | 0 | -300.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 716 · loops: 1181209 · loops over 5s: 68 (0.01%)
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
