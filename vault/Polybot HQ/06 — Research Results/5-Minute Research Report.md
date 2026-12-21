---
polybot_auto: true
updated: 2026-12-21 21:17 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-21 20:35 UTC | 34530 checkpoints logged | 31725 graded | 7020 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6972 settled rounds observed · 929 alerts (910 delivered) · **237 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6657 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 671
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1577 on 6972 rounds -> model sharper
3. **Simulated profit after fees:** -240.60 on 237 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.50
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 237 trades at the live 0.11 coefficient -260.92 · zero fee -112.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 445/910 · 10s 395/910 · 20s 332/910 · 30s 237/910
5. **Max drawdown:** -295.87
6. **Loop health and missing data:** 667 runs, stalls over 5s 65/1100367 loops, longest BTC price gap 1162.7s · checks with no market quote 2691/34258 (book fallback used 11816) · bad close samples 153 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 237/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 237/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 560/908 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 237 tickets at every delay (right 100/237): 5s -336.77 · 10s -342.43 · 20s -328.55 · 30s -240.60. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 208, of which right 142/208. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5841 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5795 | 66.0% | 65.4% | +0.005 | -0.006 to +0.017 | $+311.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 5804 | 67.9% | 67.6% | +0.003 | -0.009 to +0.015 | $+163.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2877 | 44.7% | 38.2% | +0.065 | +0.048 to +0.081 | $+1861.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1123 | 63.7% | 50.6% | +0.130 | +0.103 to +0.158 | $+1464.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2097 -> **model is sharper**

## 3:30 left (6185 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6125 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+871.12 | PASSES |
| Lean (bet the side BTC is on now) | 6138 | 72.6% | 71.9% | +0.007 | -0.004 to +0.018 | $+435.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3501 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1650.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 672 | 63.2% | 51.0% | +0.122 | +0.087 to +0.158 | $+822.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1885 -> **model is sharper**

## 3:00 left (6304 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6216 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1489.46 | PASSES |
| Lean (bet the side BTC is on now) | 6231 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+385.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3950 | 31.8% | 28.2% | +0.037 | +0.025 to +0.049 | $+1460.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 225 | 84.0% | 72.2% | +0.118 | +0.070 to +0.166 | $+265.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (6734 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6299 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1619.45 | PASSES |
| Lean (bet the side BTC is on now) | 6214 | 82.2% | 80.0% | +0.022 | +0.013 to +0.031 | $+1393.38 | PASSES |
| Edge (model beats the ask by 3c+) | 5027 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1019.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1293 -> **model is sharper**

## 1:00 left (6661 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4997 | 49.7% | 46.6% | +0.031 | +0.022 to +0.040 | $+1549.66 | PASSES |
| Lean (bet the side BTC is on now) | 4168 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2085.84 | PASSES |
| Edge (model beats the ask by 3c+) | 5857 | 15.0% | 11.9% | +0.031 | +0.024 to +0.037 | $+1795.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6986, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6984, bias $-1.45, sd $34.98 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7724 | 3959 | 55% | 57% |
| 60%-70% | 7072 | 4308 | 65% | 70% |
| 70%-80% | 5638 | 3849 | 75% | 83% |
| 80%-90% | 11280 | 5200 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6972 | 31545 | 0.154 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7020 (6972 with decision logging, v16+)
- Markets with a signal: 2027
- Alerts attempted: 929 · delivered: 910 · delivery failed: 19
- Simulated fills (quote available, size not verified): 237
- Expired alerts: 673 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 827 markets, would have won 568, +777.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 370 markets, would have won 295, +983.78 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 40 markets, would have won 30, +47.64 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 858/910 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7328 · valid comparisons: 6657
- Missing/untrusted: 153 sampling gaps (>6s hole or <20 samples), 480 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $16.54, worst $559.71
- Coinbase would have named the wrong winner: 146/6657 (2.2%)
- Rounds settling within $10 of the target: 787, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1931, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3376, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 908 (goal: 300)
- Simulated paper trades: 237 · no-trade (expired/unconfirmed): 671
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 100/237 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -240.60 at $10 a trade · max drawdown: -295.87

## Ticket speed (measured, not assumed)

- Tickets: 929
- Coinbase trade -> we received it: median 996 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 445/908 | 463 | 0 | +497.08 |
| 10s | 395/908 | 513 | 0 | +387.94 |
| 20s | 332/908 | 576 | 0 | +92.08 |
| 30s | 237/908 | 671 | 0 | -240.60 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 667 · loops: 1100367 · loops over 5s: 65 (0.01%)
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
