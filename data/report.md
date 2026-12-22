# polybot report

Updated 2026-12-22 22:16 UTC | 35885 checkpoints logged | 32819 graded | 7293 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7245 settled rounds observed · 971 alerts (952 delivered) · **248 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 148/6917 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 708
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 7245 rounds -> model sharper
3. **Simulated profit after fees:** -316.07 on 248 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.75 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 248 trades at the live 0.11 coefficient -337.33 · zero fee -181.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 472/952 · 10s 411/952 · 20s 344/952 · 30s 248/952
5. **Max drawdown:** -364.20
6. **Loop health and missing data:** 694 runs, stalls over 5s 67/1144912 loops, longest BTC price gap 1162.7s · checks with no market quote 2952/35613 (book fallback used 12171) · bad close samples 159 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 248/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 248/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 584/951 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 248 tickets at every delay (right 102/248): 5s -410.85 · 10s -417.89 · 20s -404.02 · 30s -316.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 224, of which right 153/224. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6014 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5968 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+310.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 5977 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+201.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2954 | 45.1% | 38.4% | +0.067 | +0.051 to +0.083 | $+1973.99 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1166 | 63.8% | 50.7% | +0.131 | +0.104 to +0.158 | $+1530.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2096 -> **model is sharper**

## 3:30 left (6374 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6313 | 65.9% | 64.4% | +0.015 | +0.004 to +0.026 | $+943.56 | PASSES |
| Lean (bet the side BTC is on now) | 6326 | 72.6% | 71.8% | +0.008 | -0.003 to +0.019 | $+501.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3610 | 37.8% | 33.0% | +0.048 | +0.034 to +0.062 | $+1733.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 697 | 62.8% | 51.0% | +0.119 | +0.084 to +0.153 | $+826.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1885 -> **model is sharper**

## 3:00 left (6505 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6415 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1649.32 | PASSES |
| Lean (bet the side BTC is on now) | 6431 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+398.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4060 | 32.1% | 28.2% | +0.039 | +0.027 to +0.051 | $+1574.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 236 | 84.7% | 72.2% | +0.125 | +0.079 to +0.172 | $+295.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (7002 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6556 | 62.0% | 59.4% | +0.026 | +0.017 to +0.035 | $+1690.23 | PASSES |
| Lean (bet the side BTC is on now) | 6467 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1485.90 | PASSES |
| Edge (model beats the ask by 3c+) | 5234 | 22.0% | 19.9% | +0.021 | +0.012 to +0.030 | $+1102.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 205 | 91.2% | 72.5% | +0.187 | +0.148 to +0.227 | $+384.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1298 -> **model is sharper**

## 1:00 left (6924 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5211 | 49.8% | 46.7% | +0.031 | +0.023 to +0.040 | $+1630.74 | PASSES |
| Lean (bet the side BTC is on now) | 4354 | 86.6% | 81.6% | +0.050 | +0.041 to +0.060 | $+2197.18 | PASSES |
| Edge (model beats the ask by 3c+) | 6085 | 15.0% | 11.9% | +0.030 | +0.024 to +0.037 | $+1833.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7259, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7257, bias $-1.41, sd $34.47 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7992 | 4093 | 55% | 57% |
| 60%-70% | 7294 | 4459 | 65% | 71% |
| 70%-80% | 5842 | 3990 | 75% | 83% |
| 80%-90% | 11680 | 5394 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7245 | 32639 | 0.1537 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7293 (7245 with decision logging, v16+)
- Markets with a signal: 2106
- Alerts attempted: 971 · delivered: 952 · delivery failed: 19
- Simulated fills (quote available, size not verified): 248
- Expired alerts: 704 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 854 markets, would have won 589, +811.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 380 markets, would have won 305, +1034.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 900/952 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7625 · valid comparisons: 6917
- Missing/untrusted: 159 sampling gaps (>6s hole or <20 samples), 511 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $16.23, worst $559.71
- Coinbase would have named the wrong winner: 148/6917 (2.1%)
- Rounds settling within $10 of the target: 827, wrong winner 137 (17%)
- Rounds settling within $25 of the target: 2023, wrong winner 144 (7%)
- Rounds settling within $50 of the target: 3539, wrong winner 144 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 951 (goal: 300)
- Simulated paper trades: 248 · no-trade (expired/unconfirmed): 703
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/248 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -316.07 at $10 a trade · max drawdown: -364.20

## Ticket speed (measured, not assumed)

- Tickets: 971
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 472/951 | 479 | 0 | +462.49 |
| 10s | 411/951 | 540 | 0 | +316.22 |
| 20s | 344/951 | 607 | 0 | +24.36 |
| 30s | 248/951 | 703 | 0 | -316.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 694 · loops: 1144912 · loops over 5s: 67 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
