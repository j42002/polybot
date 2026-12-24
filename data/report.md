# polybot report

Updated 2026-12-24 18:02 UTC | 38174 checkpoints logged | 34782 graded | 7755 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7707 settled rounds observed · 1048 alerts (1024 delivered) · **264 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7360 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 771
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1571 on 7707 rounds -> model sharper
3. **Simulated profit after fees:** -282.79 on 264 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.51 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 264 trades at the live 0.11 coefficient -305.40 · zero fee -139.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 508/1024 · 10s 443/1024 · 20s 361/1024 · 30s 264/1024
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 740 runs, stalls over 5s 74/1220786 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/37902 (book fallback used 13066) · bad close samples 168 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 264/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 264/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 630/1023 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 264 tickets at every delay (right 110/264): 5s -374.22 · 10s -380.62 · 20s -370.74 · 30s -282.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 244, of which right 167/244. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6299 | 66.0% | 65.4% | +0.007 | -0.005 to +0.018 | $+413.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 6308 | 67.9% | 67.6% | +0.004 | -0.008 to +0.015 | $+231.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3123 | 45.0% | 38.5% | +0.065 | +0.050 to +0.081 | $+2041.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1242 | 63.8% | 50.7% | +0.131 | +0.105 to +0.157 | $+1626.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6737 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6676 | 66.0% | 64.3% | +0.017 | +0.007 to +0.028 | $+1151.06 | PASSES |
| Lean (bet the side BTC is on now) | 6689 | 72.7% | 71.8% | +0.009 | -0.002 to +0.019 | $+576.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3810 | 38.2% | 33.1% | +0.051 | +0.038 to +0.064 | $+1940.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 741 | 63.4% | 50.9% | +0.125 | +0.092 to +0.159 | $+928.79 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1885 -> **model is sharper**

## 3:00 left (6899 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6807 | 66.3% | 63.6% | +0.027 | +0.017 to +0.036 | $+1826.85 | PASSES |
| Lean (bet the side BTC is on now) | 6823 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+477.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4276 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1633.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 249 | 85.5% | 72.2% | +0.134 | +0.090 to +0.178 | $+332.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1678 -> **model is sharper**

## 2:00 left (7437 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6972 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1784.68 | PASSES |
| Lean (bet the side BTC is on now) | 6877 | 82.3% | 79.9% | +0.024 | +0.016 to +0.033 | $+1674.60 | PASSES |
| Edge (model beats the ask by 3c+) | 5545 | 22.0% | 19.9% | +0.020 | +0.012 to +0.029 | $+1132.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1285 vs market 0.1291 -> **model is sharper**

## 1:00 left (7364 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5541 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1662.61 | PASSES |
| Lean (bet the side BTC is on now) | 4634 | 86.8% | 81.7% | +0.050 | +0.041 to +0.060 | $+2325.76 | PASSES |
| Edge (model beats the ask by 3c+) | 6481 | 14.8% | 11.9% | +0.029 | +0.022 to +0.035 | $+1861.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7721, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7719, bias $-1.49, sd $33.78 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8478 | 4347 | 55% | 57% |
| 60%-70% | 7715 | 4724 | 65% | 71% |
| 70%-80% | 6165 | 4218 | 75% | 83% |
| 80%-90% | 12413 | 5733 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7707 | 34602 | 0.1533 | 0.1571 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7755 (7707 with decision logging, v16+)
- Markets with a signal: 2239
- Alerts attempted: 1048 · delivered: 1024 · delivery failed: 24
- Simulated fills (quote available, size not verified): 264
- Expired alerts: 760 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 898 markets, would have won 621, +870.85 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 394 markets, would have won 317, +1082.40 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 48 markets, would have won 38, +74.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 971/1024 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8131 · valid comparisons: 7360
- Missing/untrusted: 168 sampling gaps (>6s hole or <20 samples), 565 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.75, worst $559.71
- Coinbase would have named the wrong winner: 154/7360 (2.1%)
- Rounds settling within $10 of the target: 870, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2167, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3786, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1023 (goal: 300)
- Simulated paper trades: 264 · no-trade (expired/unconfirmed): 759
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 110/264 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -282.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1048
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 508/1023 | 515 | 0 | +602.21 |
| 10s | 443/1023 | 580 | 0 | +453.54 |
| 20s | 361/1023 | 662 | 0 | +47.07 |
| 30s | 264/1023 | 759 | 0 | -282.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 740 · loops: 1220786 · loops over 5s: 74 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
