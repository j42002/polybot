---
polybot_auto: true
updated: 2026-12-25 01:46 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 01:39 UTC | 38593 checkpoints logged | 35203 graded | 7842 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7794 settled rounds observed · 1067 alerts (1043 delivered) · **266 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 155/7443 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 776
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7794 rounds -> model sharper
3. **Simulated profit after fees:** -281.52 on 266 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.49 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 266 trades at the live 0.11 coefficient -304.27 · zero fee -137.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 515/1043 · 10s 449/1043 · 20s 364/1043 · 30s 267/1043
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 748 runs, stalls over 5s 78/1233980 loops, longest BTC price gap 1162.7s · checks with no market quote 3278/38321 (book fallback used 13264) · bad close samples 169 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 266/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 266/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 641/1041 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 266 tickets at every delay (right 111/266): 5s -372.95 · 10s -379.35 · 20s -369.47 · 30s -281.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 248, of which right 169/248. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6430 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6384 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+444.64 | NO EDGE |
| Lean (bet the side BTC is on now) | 6393 | 67.9% | 67.5% | +0.003 | -0.008 to +0.015 | $+219.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3162 | 45.1% | 38.5% | +0.066 | +0.050 to +0.082 | $+2085.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1257 | 63.8% | 50.6% | +0.132 | +0.106 to +0.158 | $+1653.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2098 -> **model is sharper**

## 3:30 left (6822 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6761 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1151.51 | PASSES |
| Lean (bet the side BTC is on now) | 6774 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+532.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3865 | 38.2% | 33.1% | +0.050 | +0.037 to +0.064 | $+1946.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 756 | 63.1% | 50.8% | +0.123 | +0.089 to +0.156 | $+926.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1886 -> **model is sharper**

## 3:00 left (6984 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6892 | 66.3% | 63.5% | +0.027 | +0.018 to +0.037 | $+1892.86 | PASSES |
| Lean (bet the side BTC is on now) | 6908 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+456.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4327 | 32.2% | 28.3% | +0.039 | +0.027 to +0.051 | $+1696.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 250 | 85.6% | 72.2% | +0.134 | +0.090 to +0.178 | $+335.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1681 -> **model is sharper**

## 2:00 left (7521 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7054 | 62.0% | 59.4% | +0.026 | +0.018 to +0.034 | $+1827.80 | PASSES |
| Lean (bet the side BTC is on now) | 6956 | 82.2% | 79.8% | +0.024 | +0.015 to +0.033 | $+1671.51 | PASSES |
| Edge (model beats the ask by 3c+) | 5607 | 22.1% | 20.0% | +0.022 | +0.013 to +0.030 | $+1211.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1297 -> **model is sharper**

## 1:00 left (7446 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5607 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1702.02 | PASSES |
| Lean (bet the side BTC is on now) | 4688 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2322.72 | PASSES |
| Edge (model beats the ask by 3c+) | 6547 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1889.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7808, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7806, bias $-1.50, sd $33.65 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8599 | 4402 | 55% | 57% |
| 60%-70% | 7820 | 4787 | 65% | 71% |
| 70%-80% | 6228 | 4263 | 75% | 83% |
| 80%-90% | 12545 | 5794 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7794 | 35023 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7842 (7794 with decision logging, v16+)
- Markets with a signal: 2269
- Alerts attempted: 1067 · delivered: 1043 · delivery failed: 24
- Simulated fills (quote available, size not verified): 267
- Expired alerts: 776 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 906 markets, would have won 625, +868.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 398 markets, would have won 319, +1085.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 989/1043 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8219 · valid comparisons: 7443
- Missing/untrusted: 169 sampling gaps (>6s hole or <20 samples), 569 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.67, worst $559.71
- Coinbase would have named the wrong winner: 155/7443 (2.1%)
- Rounds settling within $10 of the target: 880, wrong winner 144 (16%)
- Rounds settling within $25 of the target: 2188, wrong winner 151 (7%)
- Rounds settling within $50 of the target: 3827, wrong winner 151 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1041 (goal: 300)
- Simulated paper trades: 266 · no-trade (expired/unconfirmed): 775
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 111/266 = 42% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -281.52 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1067
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 514/1041 | 527 | 0 | +593.97 |
| 10s | 448/1041 | 593 | 0 | +437.86 |
| 20s | 363/1041 | 678 | 0 | +48.34 |
| 30s | 266/1041 | 775 | 0 | -281.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 748 · loops: 1233980 · loops over 5s: 78 (0.01%)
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
