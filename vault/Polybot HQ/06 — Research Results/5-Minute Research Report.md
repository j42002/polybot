---
polybot_auto: true
updated: 2026-12-28 09:39 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-28 09:38 UTC | 42926 checkpoints logged | 38461 graded | 8718 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8670 settled rounds observed · 1148 alerts (1120 delivered) · **286 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 171/8279 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 862
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8670 rounds -> model sharper
3. **Simulated profit after fees:** -308.82 on 286 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 286 trades at the live 0.11 coefficient -333.16 · zero fee -154.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 570/1120 · 10s 498/1120 · 20s 390/1120 · 30s 286/1120
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 832 runs, stalls over 5s 86/1372556 loops, longest BTC price gap 1162.7s · checks with no market quote 4356/42654 (book fallback used 14149) · bad close samples 185 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 286/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 286/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1119 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 286 tickets at every delay (right 119/286): 5s -407.30 · 10s -413.92 · 20s -396.59 · 30s -308.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6919 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6872 | 66.0% | 65.4% | +0.007 | -0.004 to +0.017 | $+451.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 6882 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+219.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3390 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2231.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1347 | 64.1% | 50.8% | +0.133 | +0.108 to +0.159 | $+1797.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2100 -> **model is sharper**

## 3:30 left (7374 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7311 | 65.9% | 64.3% | +0.016 | +0.007 to +0.026 | $+1204.56 | PASSES |
| Lean (bet the side BTC is on now) | 7326 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+584.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4149 | 38.3% | 33.4% | +0.049 | +0.036 to +0.062 | $+2041.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 834 | 62.6% | 50.8% | +0.117 | +0.085 to +0.149 | $+979.43 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (7576 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7481 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1939.55 | PASSES |
| Lean (bet the side BTC is on now) | 7497 | 75.7% | 75.0% | +0.007 | -0.002 to +0.016 | $+535.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4665 | 32.2% | 28.4% | +0.037 | +0.026 to +0.049 | $+1743.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 85.6% | 72.1% | +0.135 | +0.093 to +0.177 | $+365.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1686 -> **model is sharper**

## 2:00 left (8304 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7799 | 61.8% | 59.4% | +0.024 | +0.016 to +0.032 | $+1879.90 | PASSES |
| Lean (bet the side BTC is on now) | 7693 | 81.8% | 79.7% | +0.021 | +0.013 to +0.029 | $+1615.67 | PASSES |
| Edge (model beats the ask by 3c+) | 6171 | 22.4% | 20.1% | +0.023 | +0.015 to +0.031 | $+1426.35 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 244 | 90.2% | 72.2% | +0.180 | +0.142 to +0.218 | $+439.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1309 -> **model is sharper**

## 1:00 left (8288 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6282 | 50.4% | 47.3% | +0.031 | +0.023 to +0.038 | $+1935.40 | PASSES |
| Lean (bet the side BTC is on now) | 5267 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2679.79 | PASSES |
| Edge (model beats the ask by 3c+) | 7297 | 14.6% | 11.9% | +0.027 | +0.021 to +0.032 | $+1942.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0836 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8684, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8682, bias $-1.35, sd $32.30 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9396 | 4827 | 55% | 57% |
| 60%-70% | 8534 | 5239 | 65% | 71% |
| 70%-80% | 6828 | 4695 | 75% | 83% |
| 80%-90% | 13692 | 6392 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8670 | 38281 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8718 (8670 with decision logging, v16+)
- Markets with a signal: 2469
- Alerts attempted: 1148 · delivered: 1120 · delivery failed: 28
- Simulated fills (quote available, size not verified): 286
- Expired alerts: 834 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 988 markets, would have won 683, +960.11 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 435 markets, would have won 349, +1176.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 57 markets, would have won 47, +105.27 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1065/1120 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9141 · valid comparisons: 8279
- Missing/untrusted: 185 sampling gaps (>6s hole or <20 samples), 639 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.90, worst $559.71
- Coinbase would have named the wrong winner: 171/8279 (2.1%)
- Rounds settling within $10 of the target: 1045, wrong winner 160 (15%)
- Rounds settling within $25 of the target: 2534, wrong winner 167 (7%)
- Rounds settling within $50 of the target: 4385, wrong winner 167 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1119 (goal: 300)
- Simulated paper trades: 286 · no-trade (expired/unconfirmed): 833
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 119/286 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -308.82 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1148
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 570/1119 | 549 | 0 | +697.32 |
| 10s | 498/1119 | 621 | 0 | +512.04 |
| 20s | 390/1119 | 729 | 0 | +23.38 |
| 30s | 286/1119 | 833 | 0 | -308.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 832 · loops: 1372556 · loops over 5s: 86 (0.01%)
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
