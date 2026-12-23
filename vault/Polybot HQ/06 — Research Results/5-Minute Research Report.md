---
polybot_auto: true
updated: 2026-12-23 07:07 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 06:50 UTC | 36357 checkpoints logged | 33188 graded | 7389 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7341 settled rounds observed · 981 alerts (962 delivered) · **251 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7009 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 715
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7341 rounds -> model sharper
3. **Simulated profit after fees:** -314.39 on 251 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.72 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 251 trades at the live 0.11 coefficient -335.92 · zero fee -178.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 480/962 · 10s 417/962 · 20s 347/962 · 30s 251/962
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 703 runs, stalls over 5s 67/1159761 loops, longest BTC price gap 1162.7s · checks with no market quote 3056/36085 (book fallback used 12277) · bad close samples 161 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 251/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 251/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 588/960 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 251 tickets at every delay (right 103/251): 5s -415.32 · 10s -422.36 · 20s -402.34 · 30s -314.39. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 228, of which right 155/228. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6069 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6023 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+324.41 | NO EDGE |
| Lean (bet the side BTC is on now) | 6032 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+208.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2983 | 45.1% | 38.4% | +0.066 | +0.050 to +0.082 | $+1974.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1178 | 63.8% | 50.7% | +0.131 | +0.104 to +0.157 | $+1538.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6436 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6375 | 65.9% | 64.3% | +0.015 | +0.005 to +0.026 | $+970.48 | PASSES |
| Lean (bet the side BTC is on now) | 6388 | 72.6% | 71.8% | +0.007 | -0.003 to +0.018 | $+477.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3643 | 37.8% | 33.0% | +0.048 | +0.034 to +0.062 | $+1754.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 702 | 62.7% | 51.0% | +0.117 | +0.082 to +0.152 | $+821.66 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1885 -> **model is sharper**

## 3:00 left (6575 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6485 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1672.94 | PASSES |
| Lean (bet the side BTC is on now) | 6501 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+430.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4090 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1564.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 240 | 85.0% | 72.3% | +0.127 | +0.081 to +0.172 | $+304.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7092 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6641 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1718.47 | PASSES |
| Lean (bet the side BTC is on now) | 6551 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1495.68 | PASSES |
| Edge (model beats the ask by 3c+) | 5300 | 22.1% | 19.9% | +0.021 | +0.012 to +0.030 | $+1117.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 206 | 91.3% | 72.5% | +0.188 | +0.148 to +0.227 | $+386.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7016 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5273 | 49.9% | 46.8% | +0.031 | +0.023 to +0.040 | $+1653.77 | PASSES |
| Lean (bet the side BTC is on now) | 4410 | 86.6% | 81.6% | +0.051 | +0.041 to +0.061 | $+2242.29 | PASSES |
| Edge (model beats the ask by 3c+) | 6163 | 14.9% | 12.0% | +0.030 | +0.023 to +0.036 | $+1841.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7355, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7353, bias $-1.44, sd $34.37 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8077 | 4144 | 55% | 57% |
| 60%-70% | 7377 | 4511 | 65% | 71% |
| 70%-80% | 5896 | 4033 | 75% | 83% |
| 80%-90% | 11827 | 5466 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7341 | 33008 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7389 (7341 with decision logging, v16+)
- Markets with a signal: 2128
- Alerts attempted: 981 · delivered: 962 · delivery failed: 19
- Simulated fills (quote available, size not verified): 251
- Expired alerts: 711 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 865 markets, would have won 597, +823.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 380 markets, would have won 305, +1034.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 45 markets, would have won 35, +65.05 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 910/962 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7724 · valid comparisons: 7009
- Missing/untrusted: 161 sampling gaps (>6s hole or <20 samples), 516 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $16.13, worst $559.71
- Coinbase would have named the wrong winner: 149/7009 (2.1%)
- Rounds settling within $10 of the target: 838, wrong winner 138 (16%)
- Rounds settling within $25 of the target: 2044, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3576, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 960 (goal: 300)
- Simulated paper trades: 251 · no-trade (expired/unconfirmed): 709
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 103/251 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -314.39 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 981
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 479/960 | 481 | 0 | +456.07 |
| 10s | 416/960 | 544 | 0 | +308.92 |
| 20s | 347/960 | 613 | 0 | +26.04 |
| 30s | 251/960 | 709 | 0 | -314.39 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 703 · loops: 1159761 · loops over 5s: 67 (0.01%)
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
