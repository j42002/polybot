---
polybot_auto: true
updated: 2026-12-25 00:28 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-24 23:45 UTC | 38490 checkpoints logged | 35100 graded | 7821 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7773 settled rounds observed · 1063 alerts (1039 delivered) · **266 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7423 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 774
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7773 rounds -> model sharper
3. **Simulated profit after fees:** -281.52 on 266 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.49 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 266 trades at the live 0.11 coefficient -304.27 · zero fee -137.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 513/1039 · 10s 447/1039 · 20s 363/1039 · 30s 266/1039
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 746 runs, stalls over 5s 78/1230680 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38218 (book fallback used 13222) · bad close samples 169 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 266/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 266/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 639/1038 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 266 tickets at every delay (right 111/266): 5s -372.95 · 10s -379.35 · 20s -369.47 · 30s -281.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 247, of which right 168/247. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6410 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6364 | 66.0% | 65.3% | +0.007 | -0.005 to +0.018 | $+423.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 6373 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+200.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3154 | 45.0% | 38.4% | +0.066 | +0.050 to +0.081 | $+2066.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1253 | 63.8% | 50.6% | +0.131 | +0.105 to +0.157 | $+1644.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2098 -> **model is sharper**

## 3:30 left (6801 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6740 | 66.0% | 64.3% | +0.017 | +0.007 to +0.028 | $+1162.55 | PASSES |
| Lean (bet the side BTC is on now) | 6753 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+541.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3856 | 38.1% | 33.1% | +0.050 | +0.037 to +0.064 | $+1937.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 754 | 63.1% | 50.8% | +0.123 | +0.090 to +0.157 | $+927.55 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (6963 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6871 | 66.2% | 63.5% | +0.027 | +0.018 to +0.037 | $+1871.64 | PASSES |
| Lean (bet the side BTC is on now) | 6887 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+462.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4318 | 32.1% | 28.3% | +0.039 | +0.027 to +0.051 | $+1676.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 250 | 85.6% | 72.2% | +0.134 | +0.090 to +0.178 | $+335.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1680 -> **model is sharper**

## 2:00 left (7500 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7033 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1813.76 | PASSES |
| Lean (bet the side BTC is on now) | 6935 | 82.3% | 79.8% | +0.024 | +0.016 to +0.033 | $+1680.22 | PASSES |
| Edge (model beats the ask by 3c+) | 5592 | 22.1% | 20.0% | +0.021 | +0.013 to +0.030 | $+1190.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1295 -> **model is sharper**

## 1:00 left (7426 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5590 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1697.27 | PASSES |
| Lean (bet the side BTC is on now) | 4673 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2329.20 | PASSES |
| Edge (model beats the ask by 3c+) | 6531 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1893.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7787, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7785, bias $-1.49, sd $33.69 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8575 | 4389 | 55% | 57% |
| 60%-70% | 7790 | 4771 | 65% | 71% |
| 70%-80% | 6212 | 4249 | 75% | 83% |
| 80%-90% | 12512 | 5779 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7773 | 34920 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7821 (7773 with decision logging, v16+)
- Markets with a signal: 2263
- Alerts attempted: 1063 · delivered: 1039 · delivery failed: 24
- Simulated fills (quote available, size not verified): 266
- Expired alerts: 773 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 903 markets, would have won 623, +864.12 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 398 markets, would have won 319, +1085.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 985/1039 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8197 · valid comparisons: 7423
- Missing/untrusted: 169 sampling gaps (>6s hole or <20 samples), 567 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.69, worst $559.71
- Coinbase would have named the wrong winner: 154/7423 (2.1%)
- Rounds settling within $10 of the target: 878, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2183, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3818, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1038 (goal: 300)
- Simulated paper trades: 266 · no-trade (expired/unconfirmed): 772
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 111/266 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -281.52 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1063
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 513/1038 | 525 | 0 | +589.77 |
| 10s | 447/1038 | 591 | 0 | +433.66 |
| 20s | 363/1038 | 675 | 0 | +48.34 |
| 30s | 266/1038 | 772 | 0 | -281.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 746 · loops: 1230680 · loops over 5s: 78 (0.01%)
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
