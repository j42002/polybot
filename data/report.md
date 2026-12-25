# polybot report

Updated 2026-12-25 14:58 UTC | 39325 checkpoints logged | 35927 graded | 7993 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7945 settled rounds observed · 1088 alerts (1064 delivered) · **271 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7585 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 788
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1575 on 7945 rounds -> model sharper
3. **Simulated profit after fees:** -296.82 on 271 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.51 to +0.32
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 271 trades at the live 0.11 coefficient -319.88 · zero fee -150.93. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 531/1064 · 10s 463/1064 · 20s 370/1064 · 30s 272/1064
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 762 runs, stalls over 5s 78/1257080 loops, longest BTC price gap 1162.7s · checks with no market quote 3286/39053 (book fallback used 13613) · bad close samples 172 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 271/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 271/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 656/1062 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 271 tickets at every delay (right 113/271): 5s -387.19 · 10s -393.57 · 20s -384.77 · 30s -296.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 259, of which right 178/259. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6573 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6527 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+448.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 6536 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+262.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3231 | 45.4% | 38.6% | +0.067 | +0.052 to +0.083 | $+2173.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1288 | 64.1% | 50.7% | +0.134 | +0.108 to +0.160 | $+1723.87 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2097 -> **model is sharper**

## 3:30 left (6969 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6908 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1162.89 | PASSES |
| Lean (bet the side BTC is on now) | 6921 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+550.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3945 | 38.2% | 33.1% | +0.051 | +0.037 to +0.064 | $+1998.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 771 | 63.0% | 50.9% | +0.122 | +0.089 to +0.155 | $+939.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7131 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7038 | 66.2% | 63.5% | +0.027 | +0.017 to +0.036 | $+1878.98 | PASSES |
| Lean (bet the side BTC is on now) | 7054 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+484.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4407 | 32.3% | 28.3% | +0.040 | +0.028 to +0.052 | $+1763.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (7666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7189 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1842.51 | PASSES |
| Lean (bet the side BTC is on now) | 7089 | 82.2% | 79.8% | +0.023 | +0.015 to +0.032 | $+1635.73 | PASSES |
| Edge (model beats the ask by 3c+) | 5715 | 22.1% | 19.9% | +0.021 | +0.013 to +0.030 | $+1217.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 215 | 90.7% | 72.4% | +0.183 | +0.144 to +0.223 | $+393.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1295 -> **model is sharper**

## 1:00 left (7588 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5717 | 49.9% | 46.9% | +0.030 | +0.022 to +0.038 | $+1739.42 | PASSES |
| Lean (bet the side BTC is on now) | 4777 | 86.7% | 81.8% | +0.050 | +0.040 to +0.059 | $+2383.65 | PASSES |
| Edge (model beats the ask by 3c+) | 6674 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1932.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0828 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7959, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7957, bias $-1.48, sd $33.45 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8784 | 4496 | 55% | 57% |
| 60%-70% | 7972 | 4881 | 65% | 71% |
| 70%-80% | 6354 | 4344 | 75% | 83% |
| 80%-90% | 12806 | 5916 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7945 | 35747 | 0.1535 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7993 (7945 with decision logging, v16+)
- Markets with a signal: 2318
- Alerts attempted: 1088 · delivered: 1064 · delivery failed: 24
- Simulated fills (quote available, size not verified): 272
- Expired alerts: 792 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 928 markets, would have won 640, +892.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 405 markets, would have won 324, +1100.03 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 50 markets, would have won 40, +82.17 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1009/1064 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8373 · valid comparisons: 7585
- Missing/untrusted: 172 sampling gaps (>6s hole or <20 samples), 578 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.53, worst $559.71
- Coinbase would have named the wrong winner: 156/7585 (2.1%)
- Rounds settling within $10 of the target: 894, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2228, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3900, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1062 (goal: 300)
- Simulated paper trades: 271 · no-trade (expired/unconfirmed): 791
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 113/271 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -296.82 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1088
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 530/1062 | 532 | 0 | +632.18 |
| 10s | 462/1062 | 600 | 0 | +463.67 |
| 20s | 369/1062 | 693 | 0 | +22.67 |
| 30s | 271/1062 | 791 | 0 | -296.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 762 · loops: 1257080 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
