# polybot report

Updated 2026-12-08 05:27 UTC | 17042 checkpoints logged | 16416 graded | 3472 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3424 settled rounds observed · 519 alerts (512 delivered) · **134 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 90/3270 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 277
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 3424 rounds -> model sharper
3. **Simulated profit after fees:** -155.65 on 134 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.16 to +0.84
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 134 trades at the live 0.11 coefficient -167.11 · zero fee -83.11. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 235/512 · 10s 220/512 · 20s 185/512 · 30s 134/512
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 323 runs, stalls over 5s 24/532876 loops, longest BTC price gap 21.8s · checks with no market quote 511/16770 (book fallback used 6424) · bad close samples 70 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 134/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 134/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 308/510 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 133 tickets at every delay (right 56/133): 5s -178.18 · 10s -183.31 · 20s -168.01 · 30s -145.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 101, of which right 71/101. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3133 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3096 | 66.5% | 65.4% | +0.011 | -0.005 to +0.027 | $+336.24 | NO EDGE |
| Lean (bet the side BTC is on now) | 3099 | 67.7% | 67.7% | +0.001 | -0.015 to +0.017 | $+23.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1593 | 45.3% | 38.4% | +0.068 | +0.046 to +0.090 | $+1086.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 648 | 63.0% | 50.6% | +0.124 | +0.087 to +0.161 | $+804.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2110 -> **model is sharper**

## 3:30 left (3318 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3270 | 66.4% | 64.5% | +0.019 | +0.005 to +0.034 | $+630.26 | PASSES |
| Lean (bet the side BTC is on now) | 3276 | 72.9% | 71.8% | +0.011 | -0.004 to +0.025 | $+349.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1917 | 37.8% | 33.0% | +0.047 | +0.028 to +0.066 | $+907.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 368 | 62.8% | 51.4% | +0.114 | +0.066 to +0.161 | $+417.78 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1868 -> **model is sharper**

## 3:00 left (3341 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3277 | 67.3% | 64.2% | +0.031 | +0.017 to +0.045 | $+1024.57 | PASSES |
| Lean (bet the side BTC is on now) | 3281 | 75.9% | 75.5% | +0.003 | -0.011 to +0.017 | $+112.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2131 | 31.6% | 28.1% | +0.035 | +0.018 to +0.052 | $+744.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 134 | 87.3% | 72.1% | +0.152 | +0.094 to +0.209 | $+203.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1664 -> **model is sharper**

## 2:00 left (3336 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3076 | 60.6% | 59.1% | +0.016 | +0.003 to +0.028 | $+479.42 | PASSES |
| Lean (bet the side BTC is on now) | 3013 | 82.0% | 80.3% | +0.017 | +0.004 to +0.030 | $+524.00 | PASSES |
| Edge (model beats the ask by 3c+) | 2521 | 20.7% | 19.2% | +0.014 | +0.002 to +0.027 | $+359.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 84 | 89.3% | 72.6% | +0.167 | +0.099 to +0.234 | $+139.87 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1273 -> **market is sharper**

## 1:00 left (3288 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2408 | 49.3% | 45.9% | +0.034 | +0.022 to +0.046 | $+813.53 | PASSES |
| Lean (bet the side BTC is on now) | 1966 | 86.4% | 81.4% | +0.051 | +0.036 to +0.065 | $+994.15 | PASSES |
| Edge (model beats the ask by 3c+) | 2898 | 14.7% | 11.7% | +0.030 | +0.021 to +0.040 | $+881.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0889 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3441, bias $-0.01, sd $0.28 (set BASIS_SD near 0)
- spot at open: n=3440, bias $-4.48, sd $37.75 (set BASIS_SD near 38)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4016 | 2036 | 55% | 57% |
| 60%-70% | 3596 | 2173 | 65% | 71% |
| 70%-80% | 2950 | 1969 | 75% | 82% |
| 80%-90% | 5843 | 2594 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3424 | 16236 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3472 (3424 with decision logging, v16+)
- Markets with a signal: 1119
- Alerts attempted: 519 · delivered: 512 · delivery failed: 7
- Simulated fills (quote available, size not verified): 134
- Expired alerts: 378 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 444 markets, would have won 301, +391.59 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 215 markets, would have won 171, +583.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 20 markets, would have won 14, +17.95 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 471/512 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3547 · valid comparisons: 3270
- Missing/untrusted: 70 sampling gaps (>6s hole or <20 samples), 175 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.96, typical gap $8.39, worst $359.05
- Coinbase would have named the wrong winner: 90/3270 (2.8%)
- Rounds settling within $10 of the target: 341, wrong winner 84 (25%)
- Rounds settling within $25 of the target: 850, wrong winner 90 (11%)
- Rounds settling within $50 of the target: 1495, wrong winner 90 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 511 (goal: 300)
- Simulated paper trades: 134 · no-trade (expired/unconfirmed): 377
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 56/134 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -155.65 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 519
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 235/511 | 276 | 0 | +249.46 |
| 10s | 220/511 | 291 | 0 | +198.62 |
| 20s | 185/511 | 326 | 0 | +21.61 |
| 30s | 134/511 | 377 | 0 | -155.65 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 323 · loops: 532876 · loops over 5s: 24 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
