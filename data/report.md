# polybot report

Updated 2027-01-02 03:38 UTC | 49088 checkpoints logged | 42995 graded | 9964 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9916 settled rounds observed · 1283 alerts (1246 delivered) · **329 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 199/9475 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 974
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1568 on 9916 rounds -> model sharper
3. **Simulated profit after fees:** -324.14 on 329 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.26 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 329 trades at the live 0.11 coefficient -352.11 · zero fee -147.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 656/1246 · 10s 573/1246 · 20s 436/1246 · 30s 329/1246
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 951 runs, stalls over 5s 99/1568860 loops, longest BTC price gap 1162.7s · checks with no market quote 5984/48816 (book fallback used 15316) · bad close samples 204 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 329/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 329/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 758/1245 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 329 tickets at every delay (right 139/329): 5s -409.79 · 10s -419.63 · 20s -409.90 · 30s -324.14. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 327, of which right 219/327. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7581 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7533 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+481.84 | NO EDGE |
| Lean (bet the side BTC is on now) | 7544 | 68.0% | 67.5% | +0.005 | -0.006 to +0.015 | $+349.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3712 | 45.0% | 38.6% | +0.064 | +0.049 to +0.078 | $+2364.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1480 | 63.7% | 50.7% | +0.130 | +0.106 to +0.154 | $+1921.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2093 -> **model is sharper**

## 3:30 left (8117 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8052 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1253.39 | PASSES |
| Lean (bet the side BTC is on now) | 8068 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+702.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4566 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2208.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 923 | 62.6% | 50.9% | +0.118 | +0.087 to +0.148 | $+1084.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (8379 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8278 | 65.8% | 63.5% | +0.023 | +0.015 to +0.032 | $+1938.25 | PASSES |
| Lean (bet the side BTC is on now) | 8293 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+675.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5171 | 32.3% | 28.5% | +0.038 | +0.027 to +0.049 | $+1953.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1686 -> **model is sharper**

## 2:00 left (9437 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8854 | 61.7% | 59.3% | +0.025 | +0.017 to +0.032 | $+2176.48 | PASSES |
| Lean (bet the side BTC is on now) | 8729 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1702.16 | PASSES |
| Edge (model beats the ask by 3c+) | 7075 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1640.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 281 | 90.0% | 72.2% | +0.179 | +0.143 to +0.214 | $+501.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1311 vs market 0.1312 -> **model is sharper**

## 1:00 left (9481 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7185 | 50.5% | 47.3% | +0.032 | +0.025 to +0.039 | $+2271.25 | PASSES |
| Lean (bet the side BTC is on now) | 6027 | 86.4% | 81.4% | +0.050 | +0.042 to +0.059 | $+3034.82 | PASSES |
| Edge (model beats the ask by 3c+) | 8364 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2269.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0848 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9930, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=9928, bias $-1.53, sd $30.92 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10461 | 5404 | 55% | 57% |
| 60%-70% | 9474 | 5824 | 65% | 71% |
| 70%-80% | 7654 | 5277 | 75% | 83% |
| 80%-90% | 15395 | 7263 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9916 | 42815 | 0.1534 | 0.1568 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9964 (9916 with decision logging, v16+)
- Markets with a signal: 2731
- Alerts attempted: 1283 · delivered: 1246 · delivery failed: 37
- Simulated fills (quote available, size not verified): 329
- Expired alerts: 917 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1090 markets, would have won 759, +1088.92 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 471 markets, would have won 376, +1260.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1188/1246 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10449 · valid comparisons: 9475
- Missing/untrusted: 204 sampling gaps (>6s hole or <20 samples), 732 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.74, typical gap $14.02, worst $559.71
- Coinbase would have named the wrong winner: 199/9475 (2.1%)
- Rounds settling within $10 of the target: 1257, wrong winner 184 (15%)
- Rounds settling within $25 of the target: 2992, wrong winner 195 (7%)
- Rounds settling within $50 of the target: 5138, wrong winner 195 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1245 (goal: 300)
- Simulated paper trades: 329 · no-trade (expired/unconfirmed): 916
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 139/329 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -324.14 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1283
- Coinbase trade -> we received it: median 1012 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 656/1245 | 589 | 0 | +731.55 |
| 10s | 573/1245 | 672 | 0 | +524.33 |
| 20s | 436/1245 | 809 | 0 | +37.60 |
| 30s | 329/1245 | 916 | 0 | -324.14 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 951 · loops: 1568860 · loops over 5s: 99 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
