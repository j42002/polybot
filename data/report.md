# polybot report

Updated 2026-12-22 15:36 UTC | 35521 checkpoints logged | 32579 graded | 7220 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7172 settled rounds observed · 964 alerts (945 delivered) · **248 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 147/6847 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 701
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1576 on 7172 rounds -> model sharper
3. **Simulated profit after fees:** -316.07 on 248 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.75 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 248 trades at the live 0.11 coefficient -337.33 · zero fee -181.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 470/945 · 10s 411/945 · 20s 344/945 · 30s 248/945
5. **Max drawdown:** -364.20
6. **Loop health and missing data:** 687 runs, stalls over 5s 66/1133363 loops, longest BTC price gap 1162.7s · checks with no market quote 2828/35249 (book fallback used 12122) · bad close samples 158 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 248/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 248/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 579/944 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 248 tickets at every delay (right 102/248): 5s -410.85 · 10s -417.89 · 20s -404.02 · 30s -316.07. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 222, of which right 151/222. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5986 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5940 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+310.82 | NO EDGE |
| Lean (bet the side BTC is on now) | 5949 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+199.87 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2945 | 45.1% | 38.4% | +0.067 | +0.051 to +0.083 | $+1973.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1160 | 63.8% | 50.7% | +0.131 | +0.104 to +0.158 | $+1521.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2097 -> **model is sharper**

## 3:30 left (6341 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6281 | 65.9% | 64.4% | +0.015 | +0.004 to +0.026 | $+940.13 | PASSES |
| Lean (bet the side BTC is on now) | 6294 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+473.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3589 | 37.7% | 33.0% | +0.048 | +0.034 to +0.061 | $+1710.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 693 | 62.8% | 51.0% | +0.118 | +0.083 to +0.153 | $+819.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1885 -> **model is sharper**

## 3:00 left (6469 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6380 | 66.1% | 63.6% | +0.026 | +0.016 to +0.036 | $+1630.61 | PASSES |
| Lean (bet the side BTC is on now) | 6396 | 75.8% | 75.1% | +0.006 | -0.004 to +0.016 | $+397.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4037 | 32.1% | 28.2% | +0.039 | +0.026 to +0.051 | $+1555.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 235 | 84.7% | 72.2% | +0.124 | +0.078 to +0.171 | $+292.40 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (6930 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6486 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1658.66 | PASSES |
| Lean (bet the side BTC is on now) | 6399 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1450.87 | PASSES |
| Edge (model beats the ask by 3c+) | 5177 | 21.9% | 19.9% | +0.020 | +0.011 to +0.030 | $+1059.06 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 200 | 91.0% | 72.5% | +0.185 | +0.144 to +0.225 | $+369.81 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1295 -> **model is sharper**

## 1:00 left (6853 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5155 | 49.6% | 46.6% | +0.031 | +0.022 to +0.039 | $+1580.80 | PASSES |
| Lean (bet the side BTC is on now) | 4308 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2154.38 | PASSES |
| Edge (model beats the ask by 3c+) | 6027 | 14.9% | 11.9% | +0.030 | +0.024 to +0.037 | $+1817.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7186, bias $-0.01, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7184, bias $-1.42, sd $34.59 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7948 | 4068 | 55% | 57% |
| 60%-70% | 7247 | 4428 | 65% | 71% |
| 70%-80% | 5797 | 3958 | 75% | 83% |
| 80%-90% | 11576 | 5339 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7172 | 32399 | 0.1538 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7220 (7172 with decision logging, v16+)
- Markets with a signal: 2091
- Alerts attempted: 964 · delivered: 945 · delivery failed: 19
- Simulated fills (quote available, size not verified): 248
- Expired alerts: 697 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 846 markets, would have won 582, +796.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 379 markets, would have won 304, +1028.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 44 markets, would have won 34, +61.37 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 893/945 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7548 · valid comparisons: 6847
- Missing/untrusted: 158 sampling gaps (>6s hole or <20 samples), 505 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.77, typical gap $16.31, worst $559.71
- Coinbase would have named the wrong winner: 147/6847 (2.1%)
- Rounds settling within $10 of the target: 817, wrong winner 136 (17%)
- Rounds settling within $25 of the target: 2002, wrong winner 143 (7%)
- Rounds settling within $50 of the target: 3502, wrong winner 143 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 944 (goal: 300)
- Simulated paper trades: 248 · no-trade (expired/unconfirmed): 696
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/248 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -316.07 at $10 a trade · max drawdown: -364.20

## Ticket speed (measured, not assumed)

- Tickets: 964
- Coinbase trade -> we received it: median 999 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 470/944 | 474 | 0 | +442.15 |
| 10s | 411/944 | 533 | 0 | +316.22 |
| 20s | 344/944 | 600 | 0 | +24.36 |
| 30s | 248/944 | 696 | 0 | -316.07 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 687 · loops: 1133363 · loops over 5s: 66 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
