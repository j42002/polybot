---
polybot_auto: true
updated: 2026-12-23 23:01 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 23:00 UTC | 37240 checkpoints logged | 33955 graded | 7566 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7518 settled rounds observed · 1008 alerts (986 delivered) · **256 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 152/7179 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 732
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7518 rounds -> model sharper
3. **Simulated profit after fees:** -321.38 on 256 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.71 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 256 trades at the live 0.11 coefficient -343.32 · zero fee -182.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 489/986 · 10s 426/986 · 20s 353/986 · 30s 256/986
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 720 runs, stalls over 5s 71/1187796 loops, longest BTC price gap 1162.7s · checks with no market quote 3171/36968 (book fallback used 12653) · bad close samples 165 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 256/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 256/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 600/985 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 256 tickets at every delay (right 105/256): 5s -421.46 · 10s -427.86 · 20s -409.33 · 30s -321.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6200 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6154 | 65.9% | 65.4% | +0.006 | -0.006 to +0.017 | $+359.44 | NO EDGE |
| Lean (bet the side BTC is on now) | 6163 | 67.8% | 67.6% | +0.003 | -0.009 to +0.014 | $+166.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3044 | 45.0% | 38.5% | +0.066 | +0.050 to +0.082 | $+2001.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1207 | 63.4% | 50.7% | +0.127 | +0.100 to +0.154 | $+1532.75 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6578 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6517 | 65.9% | 64.3% | +0.015 | +0.005 to +0.026 | $+1001.04 | PASSES |
| Lean (bet the side BTC is on now) | 6530 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+474.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3717 | 37.9% | 33.0% | +0.049 | +0.035 to +0.062 | $+1810.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 718 | 62.8% | 50.9% | +0.119 | +0.085 to +0.153 | $+854.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1885 -> **model is sharper**

## 3:00 left (6731 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6640 | 66.2% | 63.5% | +0.027 | +0.017 to +0.036 | $+1764.90 | PASSES |
| Lean (bet the side BTC is on now) | 6656 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+430.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4181 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1592.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 244 | 85.2% | 72.2% | +0.130 | +0.085 to +0.175 | $+318.04 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7261 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6805 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1746.02 | PASSES |
| Lean (bet the side BTC is on now) | 6713 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1560.88 | PASSES |
| Edge (model beats the ask by 3c+) | 5420 | 22.0% | 20.0% | +0.021 | +0.012 to +0.029 | $+1115.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 210 | 91.4% | 72.5% | +0.189 | +0.151 to +0.228 | $+397.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1295 -> **model is sharper**

## 1:00 left (7185 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5405 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1682.92 | PASSES |
| Lean (bet the side BTC is on now) | 4520 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2300.59 | PASSES |
| Edge (model beats the ask by 3c+) | 6315 | 14.9% | 12.0% | +0.029 | +0.023 to +0.035 | $+1831.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7532, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7530, bias $-1.48, sd $34.05 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8280 | 4241 | 55% | 57% |
| 60%-70% | 7541 | 4616 | 65% | 71% |
| 70%-80% | 6030 | 4124 | 75% | 83% |
| 80%-90% | 12093 | 5587 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7518 | 33775 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7566 (7518 with decision logging, v16+)
- Markets with a signal: 2178
- Alerts attempted: 1008 · delivered: 986 · delivery failed: 22
- Simulated fills (quote available, size not verified): 256
- Expired alerts: 730 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 882 markets, would have won 608, +834.66 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 387 markets, would have won 311, +1056.93 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 934/986 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7911 · valid comparisons: 7179
- Missing/untrusted: 165 sampling gaps (>6s hole or <20 samples), 529 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.94, worst $559.71
- Coinbase would have named the wrong winner: 152/7179 (2.1%)
- Rounds settling within $10 of the target: 858, wrong winner 141 (16%)
- Rounds settling within $25 of the target: 2107, wrong winner 148 (7%)
- Rounds settling within $50 of the target: 3683, wrong winner 148 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 985 (goal: 300)
- Simulated paper trades: 256 · no-trade (expired/unconfirmed): 729
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/256 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -321.38 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 1008
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 489/985 | 496 | 0 | +468.77 |
| 10s | 426/985 | 559 | 0 | +322.26 |
| 20s | 353/985 | 632 | 0 | +8.48 |
| 30s | 256/985 | 729 | 0 | -321.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 720 · loops: 1187796 · loops over 5s: 71 (0.01%)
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
