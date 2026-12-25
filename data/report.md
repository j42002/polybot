# polybot report

Updated 2026-12-25 02:36 UTC | 38643 checkpoints logged | 35250 graded | 7852 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7804 settled rounds observed · 1070 alerts (1046 delivered) · **268 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 155/7452 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 778
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1574 on 7804 rounds -> model sharper
3. **Simulated profit after fees:** -302.43 on 268 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.55 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 268 trades at the live 0.11 coefficient -325.32 · zero fee -157.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 516/1046 · 10s 450/1046 · 20s 365/1046 · 30s 268/1046
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 749 runs, stalls over 5s 78/1235630 loops, longest BTC price gap 1162.7s · checks with no market quote 3279/38371 (book fallback used 13286) · bad close samples 170 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 268/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 268/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 642/1045 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 268 tickets at every delay (right 111/268): 5s -393.86 · 10s -400.26 · 20s -390.38 · 30s -302.43. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 248, of which right 169/248. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6439 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6393 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+438.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 6402 | 67.9% | 67.5% | +0.003 | -0.008 to +0.015 | $+222.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3169 | 45.1% | 38.5% | +0.066 | +0.050 to +0.081 | $+2085.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1263 | 63.7% | 50.7% | +0.131 | +0.105 to +0.157 | $+1652.22 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6832 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6771 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1156.50 | PASSES |
| Lean (bet the side BTC is on now) | 6784 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+537.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3871 | 38.2% | 33.1% | +0.051 | +0.037 to +0.064 | $+1964.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 756 | 63.1% | 50.8% | +0.123 | +0.089 to +0.156 | $+926.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (6994 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6902 | 66.3% | 63.5% | +0.028 | +0.018 to +0.037 | $+1914.42 | PASSES |
| Lean (bet the side BTC is on now) | 6918 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+456.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4333 | 32.2% | 28.3% | +0.039 | +0.027 to +0.051 | $+1690.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 251 | 85.7% | 72.2% | +0.135 | +0.091 to +0.179 | $+338.54 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1681 -> **model is sharper**

## 2:00 left (7530 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7062 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1828.74 | PASSES |
| Lean (bet the side BTC is on now) | 6964 | 82.2% | 79.8% | +0.024 | +0.015 to +0.033 | $+1669.88 | PASSES |
| Edge (model beats the ask by 3c+) | 5614 | 22.1% | 20.0% | +0.022 | +0.013 to +0.030 | $+1208.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1296 -> **model is sharper**

## 1:00 left (7455 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5615 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1708.45 | PASSES |
| Lean (bet the side BTC is on now) | 4693 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2332.72 | PASSES |
| Edge (model beats the ask by 3c+) | 6555 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1894.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7818, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7816, bias $-1.50, sd $33.63 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8609 | 4408 | 55% | 57% |
| 60%-70% | 7826 | 4791 | 65% | 71% |
| 70%-80% | 6234 | 4268 | 75% | 83% |
| 80%-90% | 12570 | 5802 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7804 | 35070 | 0.1535 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7852 (7804 with decision logging, v16+)
- Markets with a signal: 2275
- Alerts attempted: 1070 · delivered: 1046 · delivery failed: 24
- Simulated fills (quote available, size not verified): 268
- Expired alerts: 778 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 908 markets, would have won 627, +876.30 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 399 markets, would have won 320, +1088.48 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 992/1046 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8230 · valid comparisons: 7452
- Missing/untrusted: 170 sampling gaps (>6s hole or <20 samples), 570 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $15.66, worst $559.71
- Coinbase would have named the wrong winner: 155/7452 (2.1%)
- Rounds settling within $10 of the target: 881, wrong winner 144 (16%)
- Rounds settling within $25 of the target: 2189, wrong winner 151 (7%)
- Rounds settling within $50 of the target: 3833, wrong winner 151 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1045 (goal: 300)
- Simulated paper trades: 268 · no-trade (expired/unconfirmed): 777
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 111/268 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -302.43 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1070
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 516/1045 | 529 | 0 | +573.06 |
| 10s | 450/1045 | 595 | 0 | +416.95 |
| 20s | 365/1045 | 680 | 0 | +27.43 |
| 30s | 268/1045 | 777 | 0 | -302.43 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 749 · loops: 1235630 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
