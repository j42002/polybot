---
polybot_auto: true
updated: 2026-12-25 10:13 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 10:13 UTC | 39063 checkpoints logged | 35670 graded | 7939 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7891 settled rounds observed · 1078 alerts (1054 delivered) · **270 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7533 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 785
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 7891 rounds -> model sharper
3. **Simulated profit after fees:** -308.52 on 270 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.56 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 270 trades at the live 0.11 coefficient -331.50 · zero fee -163.15. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 523/1054 · 10s 457/1054 · 20s 367/1054 · 30s 270/1054
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 757 runs, stalls over 5s 78/1248830 loops, longest BTC price gap 1162.7s · checks with no market quote 3282/38791 (book fallback used 13495) · bad close samples 172 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 270/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 270/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 647/1052 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 270 tickets at every delay (right 112/270): 5s -398.89 · 10s -405.27 · 20s -396.47 · 30s -308.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 252, of which right 172/252. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6523 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6477 | 66.0% | 65.3% | +0.006 | -0.005 to +0.018 | $+418.21 | NO EDGE |
| Lean (bet the side BTC is on now) | 6486 | 67.9% | 67.5% | +0.004 | -0.008 to +0.015 | $+230.29 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3210 | 45.2% | 38.6% | +0.067 | +0.051 to +0.082 | $+2136.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1277 | 64.0% | 50.7% | +0.133 | +0.107 to +0.158 | $+1694.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2099 -> **model is sharper**

## 3:30 left (6916 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6855 | 66.0% | 64.3% | +0.017 | +0.006 to +0.027 | $+1145.98 | PASSES |
| Lean (bet the side BTC is on now) | 6868 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+520.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3918 | 38.2% | 33.1% | +0.051 | +0.037 to +0.064 | $+1983.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 764 | 62.8% | 50.8% | +0.120 | +0.087 to +0.153 | $+916.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (7079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6986 | 66.3% | 63.5% | +0.028 | +0.018 to +0.037 | $+1940.09 | PASSES |
| Lean (bet the side BTC is on now) | 7002 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+464.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4382 | 32.2% | 28.3% | +0.039 | +0.028 to +0.051 | $+1716.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (7614 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7142 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1828.78 | PASSES |
| Lean (bet the side BTC is on now) | 7043 | 82.2% | 79.8% | +0.023 | +0.015 to +0.032 | $+1644.12 | PASSES |
| Edge (model beats the ask by 3c+) | 5677 | 22.1% | 20.0% | +0.021 | +0.013 to +0.030 | $+1217.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 90.7% | 72.4% | +0.183 | +0.143 to +0.222 | $+391.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7538 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5678 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1726.77 | PASSES |
| Lean (bet the side BTC is on now) | 4748 | 86.7% | 81.8% | +0.050 | +0.040 to +0.059 | $+2355.01 | PASSES |
| Edge (model beats the ask by 3c+) | 6632 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1935.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7905, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7903, bias $-1.47, sd $33.54 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8717 | 4464 | 55% | 57% |
| 60%-70% | 7927 | 4853 | 65% | 71% |
| 70%-80% | 6309 | 4315 | 75% | 83% |
| 80%-90% | 12706 | 5870 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7891 | 35490 | 0.1537 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7939 (7891 with decision logging, v16+)
- Markets with a signal: 2300
- Alerts attempted: 1078 · delivered: 1054 · delivery failed: 24
- Simulated fills (quote available, size not verified): 270
- Expired alerts: 784 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 924 markets, would have won 638, +892.20 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 402 markets, would have won 321, +1084.39 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 999/1054 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8318 · valid comparisons: 7533
- Missing/untrusted: 172 sampling gaps (>6s hole or <20 samples), 575 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.58, worst $559.71
- Coinbase would have named the wrong winner: 156/7533 (2.1%)
- Rounds settling within $10 of the target: 890, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2217, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3877, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1052 (goal: 300)
- Simulated paper trades: 270 · no-trade (expired/unconfirmed): 782
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 112/270 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -308.52 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1078
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 522/1052 | 530 | 0 | +582.83 |
| 10s | 456/1052 | 596 | 0 | +426.74 |
| 20s | 367/1052 | 685 | 0 | +21.34 |
| 30s | 270/1052 | 782 | 0 | -308.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 757 · loops: 1248830 · loops over 5s: 78 (0.01%)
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
