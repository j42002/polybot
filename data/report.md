# polybot report

Updated 2026-12-24 02:49 UTC | 37448 checkpoints logged | 34131 graded | 7609 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7561 settled rounds observed · 1013 alerts (991 delivered) · **256 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7220 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 735
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7561 rounds -> model sharper
3. **Simulated profit after fees:** -321.38 on 256 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.71 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 256 trades at the live 0.11 coefficient -343.32 · zero fee -182.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 491/991 · 10s 428/991 · 20s 354/991 · 30s 257/991
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 724 runs, stalls over 5s 71/1194396 loops, longest BTC price gap 1162.7s · checks with no market quote 3205/37176 (book fallback used 12719) · bad close samples 165 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 256/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 256/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 604/989 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 256 tickets at every delay (right 105/256): 5s -421.46 · 10s -427.86 · 20s -409.33 · 30s -321.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 234, of which right 159/234. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6231 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6185 | 66.0% | 65.4% | +0.006 | -0.005 to +0.018 | $+396.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 6194 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+192.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3060 | 45.0% | 38.5% | +0.065 | +0.049 to +0.081 | $+1989.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1211 | 63.5% | 50.7% | +0.128 | +0.101 to +0.155 | $+1550.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2096 -> **model is sharper**

## 3:30 left (6609 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6548 | 65.9% | 64.3% | +0.016 | +0.005 to +0.026 | $+1024.53 | PASSES |
| Lean (bet the side BTC is on now) | 6561 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+508.44 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3740 | 37.9% | 33.1% | +0.049 | +0.035 to +0.062 | $+1822.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 724 | 62.8% | 50.9% | +0.119 | +0.085 to +0.153 | $+862.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1885 -> **model is sharper**

## 3:00 left (6766 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6674 | 66.2% | 63.5% | +0.027 | +0.017 to +0.037 | $+1788.56 | PASSES |
| Lean (bet the side BTC is on now) | 6690 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+461.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4200 | 32.2% | 28.3% | +0.038 | +0.026 to +0.050 | $+1603.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 247 | 85.4% | 72.3% | +0.132 | +0.087 to +0.176 | $+325.39 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7299 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6841 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1755.64 | PASSES |
| Lean (bet the side BTC is on now) | 6749 | 82.2% | 79.8% | +0.023 | +0.015 to +0.032 | $+1583.46 | PASSES |
| Edge (model beats the ask by 3c+) | 5443 | 22.0% | 20.0% | +0.021 | +0.012 to +0.029 | $+1119.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 210 | 91.4% | 72.5% | +0.189 | +0.151 to +0.228 | $+397.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1295 -> **model is sharper**

## 1:00 left (7226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5438 | 50.0% | 46.9% | +0.031 | +0.023 to +0.039 | $+1673.42 | PASSES |
| Lean (bet the side BTC is on now) | 4551 | 86.7% | 81.6% | +0.050 | +0.041 to +0.060 | $+2297.27 | PASSES |
| Edge (model beats the ask by 3c+) | 6353 | 14.9% | 12.0% | +0.029 | +0.023 to +0.035 | $+1842.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7575, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7573, bias $-1.49, sd $33.97 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8324 | 4265 | 55% | 57% |
| 60%-70% | 7580 | 4641 | 65% | 71% |
| 70%-80% | 6063 | 4146 | 75% | 83% |
| 80%-90% | 12153 | 5618 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7561 | 33951 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7609 (7561 with decision logging, v16+)
- Markets with a signal: 2189
- Alerts attempted: 1013 · delivered: 991 · delivery failed: 22
- Simulated fills (quote available, size not verified): 257
- Expired alerts: 734 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 888 markets, would have won 612, +838.99 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 389 markets, would have won 313, +1066.36 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 938/991 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7955 · valid comparisons: 7220
- Missing/untrusted: 165 sampling gaps (>6s hole or <20 samples), 532 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.90, worst $559.71
- Coinbase would have named the wrong winner: 153/7220 (2.1%)
- Rounds settling within $10 of the target: 865, wrong winner 142 (16%)
- Rounds settling within $25 of the target: 2125, wrong winner 149 (7%)
- Rounds settling within $50 of the target: 3711, wrong winner 149 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 989 (goal: 300)
- Simulated paper trades: 256 · no-trade (expired/unconfirmed): 733
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/256 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -321.38 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 1013
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 490/989 | 499 | 0 | +476.52 |
| 10s | 427/989 | 562 | 0 | +330.01 |
| 20s | 353/989 | 636 | 0 | +8.48 |
| 30s | 256/989 | 733 | 0 | -321.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 724 · loops: 1194396 · loops over 5s: 71 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
