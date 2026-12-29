# polybot report

Updated 2026-12-29 04:41 UTC | 43968 checkpoints logged | 39139 graded | 8928 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8880 settled rounds observed · 1162 alerts (1131 delivered) · **290 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 174/8479 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 881
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8880 rounds -> model sharper
3. **Simulated profit after fees:** -329.49 on 290 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.51 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 290 trades at the live 0.11 coefficient -354.21 · zero fee -173.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 577/1131 · 10s 504/1131 · 20s 395/1131 · 30s 290/1131
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 852 runs, stalls over 5s 90/1405542 loops, longest BTC price gap 1162.7s · checks with no market quote 4719/43696 (book fallback used 14314) · bad close samples 189 · undelivered alerts 31 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 290/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 290/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 692/1130 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 290 tickets at every delay (right 120/290): 5s -427.90 · 10s -434.52 · 20s -417.15 · 30s -329.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 287, of which right 196/287. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6998 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6950 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+425.62 | NO EDGE |
| Lean (bet the side BTC is on now) | 6961 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+225.86 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3423 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2212.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1359 | 63.9% | 50.8% | +0.132 | +0.107 to +0.157 | $+1788.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7470 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7407 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1209.32 | PASSES |
| Lean (bet the side BTC is on now) | 7422 | 72.5% | 71.7% | +0.007 | -0.002 to +0.017 | $+554.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4199 | 38.3% | 33.3% | +0.050 | +0.037 to +0.062 | $+2079.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 845 | 62.7% | 50.8% | +0.119 | +0.087 to +0.151 | $+1003.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1889 -> **model is sharper**

## 3:00 left (7688 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7591 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1983.62 | PASSES |
| Lean (bet the side BTC is on now) | 7607 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+586.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4728 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1789.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 274 | 85.8% | 72.2% | +0.136 | +0.095 to +0.177 | $+372.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (8494 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7975 | 61.7% | 59.4% | +0.024 | +0.016 to +0.032 | $+1893.37 | PASSES |
| Lean (bet the side BTC is on now) | 7863 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1577.44 | PASSES |
| Edge (model beats the ask by 3c+) | 6318 | 22.5% | 20.1% | +0.024 | +0.016 to +0.033 | $+1538.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 252 | 90.1% | 72.1% | +0.179 | +0.142 to +0.217 | $+451.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1309 vs market 0.1314 -> **model is sharper**

## 1:00 left (8489 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6434 | 50.4% | 47.2% | +0.032 | +0.025 to +0.040 | $+2066.57 | PASSES |
| Lean (bet the side BTC is on now) | 5396 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2705.27 | PASSES |
| Edge (model beats the ask by 3c+) | 7478 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+2027.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8894, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8892, bias $-1.34, sd $32.00 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9546 | 4912 | 55% | 57% |
| 60%-70% | 8663 | 5324 | 65% | 71% |
| 70%-80% | 6933 | 4778 | 75% | 83% |
| 80%-90% | 13986 | 6543 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8880 | 38959 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8928 (8880 with decision logging, v16+)
- Markets with a signal: 2499
- Alerts attempted: 1162 · delivered: 1131 · delivery failed: 31
- Simulated fills (quote available, size not verified): 290
- Expired alerts: 841 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1002 markets, would have won 695, +985.29 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 440 markets, would have won 353, +1188.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 58 markets, would have won 48, +109.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1076/1131 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9360 · valid comparisons: 8479
- Missing/untrusted: 189 sampling gaps (>6s hole or <20 samples), 654 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.73, worst $559.71
- Coinbase would have named the wrong winner: 174/8479 (2.1%)
- Rounds settling within $10 of the target: 1087, wrong winner 163 (15%)
- Rounds settling within $25 of the target: 2616, wrong winner 170 (6%)
- Rounds settling within $50 of the target: 4514, wrong winner 170 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1130 (goal: 300)
- Simulated paper trades: 290 · no-trade (expired/unconfirmed): 840
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 120/290 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -329.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1162
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 577/1130 | 553 | 0 | +682.63 |
| 10s | 504/1130 | 626 | 0 | +489.27 |
| 20s | 395/1130 | 735 | 0 | +11.24 |
| 30s | 290/1130 | 840 | 0 | -329.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 852 · loops: 1405542 · loops over 5s: 90 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
