# polybot report

Updated 2027-01-02 08:24 UTC | 49350 checkpoints logged | 43180 graded | 10016 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9968 settled rounds observed · 1289 alerts (1251 delivered) · **331 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 200/9526 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 978
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1565 on 9968 rounds -> model sharper
3. **Simulated profit after fees:** -318.93 on 331 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.24 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 331 trades at the live 0.11 coefficient -347.09 · zero fee -140.87. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 658/1251 · 10s 575/1251 · 20s 438/1251 · 30s 331/1251
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 956 runs, stalls over 5s 100/1577106 loops, longest BTC price gap 1162.7s · checks with no market quote 6058/49078 (book fallback used 15340) · bad close samples 205 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 331/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 331/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 761/1249 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 331 tickets at every delay (right 140/331): 5s -402.36 · 10s -412.20 · 20s -404.69 · 30s -318.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 327, of which right 219/327. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7605 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7557 | 66.0% | 65.3% | +0.007 | -0.003 to +0.017 | $+512.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 7568 | 68.1% | 67.5% | +0.005 | -0.005 to +0.016 | $+402.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3723 | 44.9% | 38.6% | +0.063 | +0.049 to +0.078 | $+2355.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1484 | 63.7% | 50.7% | +0.130 | +0.106 to +0.154 | $+1928.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2090 -> **model is sharper**

## 3:30 left (8148 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8083 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1260.50 | PASSES |
| Lean (bet the side BTC is on now) | 8099 | 72.6% | 71.7% | +0.009 | -0.000 to +0.019 | $+746.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4584 | 38.2% | 33.3% | +0.048 | +0.036 to +0.060 | $+2203.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 925 | 62.7% | 50.9% | +0.118 | +0.088 to +0.149 | $+1093.76 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1885 -> **model is sharper**

## 3:00 left (8413 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8312 | 65.8% | 63.5% | +0.023 | +0.015 to +0.032 | $+1943.46 | PASSES |
| Lean (bet the side BTC is on now) | 8327 | 75.7% | 74.9% | +0.009 | -0.000 to +0.017 | $+721.70 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5197 | 32.2% | 28.5% | +0.037 | +0.027 to +0.048 | $+1937.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1683 -> **model is sharper**

## 2:00 left (9482 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8896 | 61.6% | 59.2% | +0.024 | +0.016 to +0.031 | $+2129.28 | PASSES |
| Lean (bet the side BTC is on now) | 8771 | 81.5% | 79.5% | +0.019 | +0.012 to +0.027 | $+1702.59 | PASSES |
| Edge (model beats the ask by 3c+) | 7115 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1639.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 282 | 90.1% | 72.2% | +0.179 | +0.144 to +0.214 | $+504.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1311 vs market 0.1311 -> **model is sharper**

## 1:00 left (9532 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7219 | 50.5% | 47.3% | +0.031 | +0.024 to +0.039 | $+2268.47 | PASSES |
| Lean (bet the side BTC is on now) | 6060 | 86.4% | 81.3% | +0.051 | +0.042 to +0.059 | $+3061.20 | PASSES |
| Edge (model beats the ask by 3c+) | 8412 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2278.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0849 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9982, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=9980, bias $-1.52, sd $30.86 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10502 | 5428 | 55% | 57% |
| 60%-70% | 9504 | 5846 | 65% | 71% |
| 70%-80% | 7693 | 5303 | 75% | 83% |
| 80%-90% | 15470 | 7304 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9968 | 43000 | 0.1532 | 0.1565 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 10016 (9968 with decision logging, v16+)
- Markets with a signal: 2738
- Alerts attempted: 1289 · delivered: 1251 · delivery failed: 38
- Simulated fills (quote available, size not verified): 331
- Expired alerts: 920 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1092 markets, would have won 761, +1094.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 471 markets, would have won 376, +1260.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1193/1251 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10504 · valid comparisons: 9526
- Missing/untrusted: 205 sampling gaps (>6s hole or <20 samples), 735 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.72, typical gap $13.98, worst $559.71
- Coinbase would have named the wrong winner: 200/9526 (2.1%)
- Rounds settling within $10 of the target: 1265, wrong winner 185 (15%)
- Rounds settling within $25 of the target: 3013, wrong winner 196 (7%)
- Rounds settling within $50 of the target: 5174, wrong winner 196 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1249 (goal: 300)
- Simulated paper trades: 331 · no-trade (expired/unconfirmed): 918
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 140/331 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -318.93 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1289
- Coinbase trade -> we received it: median 1012 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 658/1249 | 591 | 0 | +738.98 |
| 10s | 575/1249 | 674 | 0 | +531.76 |
| 20s | 438/1249 | 811 | 0 | +42.81 |
| 30s | 331/1249 | 918 | 0 | -318.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 956 · loops: 1577106 · loops over 5s: 100 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
