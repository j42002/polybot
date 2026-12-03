# polybot report

Updated 2026-12-03 20:11 UTC | 11347 checkpoints logged | 10964 graded | 2313 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2265 settled rounds observed · 351 alerts (345 delivered) · **106 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2195 valid rounds (3.5%) where Coinbase points at the wrong winner · missing 133
2. **Model vs market accuracy (Brier, lower is better):** model 0.1569 vs market 0.1593 on 2265 rounds -> model sharper
3. **Simulated profit after fees:** -140.99 on 106 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.54 to +0.88
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 106 trades at the live 0.11 coefficient -150.08 · zero fee -83.55. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 176/345 · 10s 166/345 · 20s 147/345 · 30s 106/345
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 212 runs, stalls over 5s 20/349736 loops, longest BTC price gap 21.8s · checks with no market quote 286/11075 (book fallback used 4575) · bad close samples 45 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 106/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 106/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 204/345 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 106 tickets at every delay (right 44/106): 5s -166.35 · 10s -168.44 · 20s -153.86 · 30s -140.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 70, of which right 45/70. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2109 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2097 | 66.6% | 65.7% | +0.008 | -0.011 to +0.028 | $+175.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 2100 | 67.3% | 68.0% | -0.007 | -0.027 to +0.013 | $-145.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1109 | 45.5% | 39.4% | +0.062 | +0.035 to +0.088 | $+685.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 468 | 62.4% | 51.2% | +0.112 | +0.068 to +0.155 | $+522.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2109 -> **model is sharper**

## 3:30 left (2217 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2196 | 65.9% | 64.6% | +0.013 | -0.005 to +0.031 | $+285.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 2202 | 72.4% | 72.0% | +0.003 | -0.015 to +0.022 | $+76.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1298 | 37.1% | 33.3% | +0.037 | +0.014 to +0.060 | $+484.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 243 | 58.0% | 51.0% | +0.070 | +0.009 to +0.131 | $+170.83 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1854 vs market 0.1876 -> **model is sharper**

## 3:00 left (2225 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2193 | 67.2% | 64.0% | +0.032 | +0.015 to +0.049 | $+703.39 | PASSES |
| Lean (bet the side BTC is on now) | 2196 | 75.9% | 75.6% | +0.003 | -0.014 to +0.020 | $+67.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1437 | 32.0% | 28.9% | +0.031 | +0.011 to +0.052 | $+449.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1661 -> **model is sharper**

## 2:00 left (2224 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2060 | 60.6% | 59.2% | +0.015 | -0.001 to +0.030 | $+303.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 2017 | 81.2% | 80.6% | +0.006 | -0.010 to +0.022 | $+120.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1681 | 20.9% | 19.4% | +0.016 | -0.000 to +0.031 | $+262.75 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 86.4% | 72.7% | +0.137 | +0.048 to +0.226 | $+80.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1299 -> **market is sharper**

## 1:00 left (2189 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1602 | 48.8% | 46.0% | +0.029 | +0.013 to +0.044 | $+457.42 | PASSES |
| Lean (bet the side BTC is on now) | 1318 | 85.3% | 81.5% | +0.038 | +0.020 to +0.056 | $+500.82 | PASSES |
| Edge (model beats the ask by 3c+) | 1953 | 14.1% | 11.4% | +0.027 | +0.015 to +0.038 | $+523.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0871 vs market 0.0911 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2308, bias $-0.02, sd $0.34 (set BASIS_SD near 0)
- spot at open: n=2307, bias $-5.14, sd $27.67 (set BASIS_SD near 28)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2589 | 1309 | 55% | 56% |
| 60%-70% | 2377 | 1436 | 65% | 69% |
| 70%-80% | 1996 | 1319 | 75% | 80% |
| 80%-90% | 3991 | 1730 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2265 | 10784 | 0.1569 | 0.1593 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2313 (2265 with decision logging, v16+)
- Markets with a signal: 785
- Alerts attempted: 351 · delivered: 345 · delivery failed: 6
- Simulated fills (quote available, size not verified): 106
- Expired alerts: 239 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 314 markets, would have won 204, +168.33 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 162 markets, would have won 125, +396.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 312/345 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2328 · valid comparisons: 2195
- Missing/untrusted: 45 sampling gaps (>6s hole or <20 samples), 80 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.76, typical gap $5.83, worst $109.38
- Coinbase would have named the wrong winner: 77/2195 (3.5%)
- Rounds settling within $10 of the target: 278, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 693, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1190, wrong winner 77 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 345 (goal: 300)
- Simulated paper trades: 106 · no-trade (expired/unconfirmed): 239
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 44/106 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -140.99 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 351
- Coinbase trade -> we received it: median 995 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1573 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 176/345 | 169 | 0 | +37.52 |
| 10s | 166/345 | 179 | 0 | +12.85 |
| 20s | 147/345 | 198 | 0 | -11.01 |
| 30s | 106/345 | 239 | 0 | -140.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 212 · loops: 349736 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
