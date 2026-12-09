# polybot report

Updated 2026-12-09 13:43 UTC | 18817 checkpoints logged | 18121 graded | 3834 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3786 settled rounds observed · 565 alerts (557 delivered) · **147 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 92/3617 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 304
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1582 on 3786 rounds -> model sharper
3. **Simulated profit after fees:** -153.97 on 147 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 147 trades at the live 0.11 coefficient -166.61 · zero fee -74.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 256/557 · 10s 238/557 · 20s 201/557 · 30s 147/557
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 357 runs, stalls over 5s 33/588958 loops, longest BTC price gap 21.8s · checks with no market quote 584/18545 (book fallback used 7124) · bad close samples 75 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 147/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 147/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 339/555 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 147 tickets at every delay (right 62/147): 5s -190.00 · 10s -197.63 · 20s -183.57 · 30s -153.97. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 109, of which right 77/109. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3457 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3420 | 66.5% | 65.6% | +0.009 | -0.006 to +0.025 | $+323.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 3423 | 67.9% | 67.7% | +0.002 | -0.014 to +0.017 | $+53.74 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1744 | 45.0% | 38.1% | +0.069 | +0.048 to +0.090 | $+1198.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 689 | 63.3% | 50.5% | +0.127 | +0.092 to +0.163 | $+878.45 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2114 -> **model is sharper**

## 3:30 left (3663 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3615 | 66.6% | 64.6% | +0.021 | +0.007 to +0.035 | $+748.11 | PASSES |
| Lean (bet the side BTC is on now) | 3621 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+405.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2111 | 37.4% | 32.8% | +0.046 | +0.028 to +0.064 | $+970.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 408 | 62.7% | 51.4% | +0.114 | +0.068 to +0.159 | $+463.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1864 -> **model is sharper**

## 3:00 left (3687 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3621 | 67.0% | 64.0% | +0.030 | +0.017 to +0.043 | $+1081.78 | PASSES |
| Lean (bet the side BTC is on now) | 3625 | 75.9% | 75.4% | +0.005 | -0.008 to +0.018 | $+173.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2345 | 31.5% | 27.9% | +0.036 | +0.020 to +0.051 | $+835.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 144 | 87.5% | 72.2% | +0.153 | +0.098 to +0.208 | $+220.18 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1669 -> **model is sharper**

## 2:00 left (3684 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3399 | 61.0% | 58.9% | +0.020 | +0.008 to +0.032 | $+694.99 | PASSES |
| Lean (bet the side BTC is on now) | 3331 | 82.2% | 80.2% | +0.020 | +0.007 to +0.032 | $+651.97 | PASSES |
| Edge (model beats the ask by 3c+) | 2777 | 20.7% | 19.2% | +0.015 | +0.003 to +0.028 | $+430.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 93 | 90.3% | 73.1% | +0.173 | +0.112 to +0.233 | $+160.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1268 -> **market is sharper**

## 1:00 left (3630 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2668 | 49.6% | 46.0% | +0.035 | +0.024 to +0.047 | $+945.88 | PASSES |
| Lean (bet the side BTC is on now) | 2181 | 86.6% | 81.4% | +0.052 | +0.038 to +0.066 | $+1128.42 | PASSES |
| Edge (model beats the ask by 3c+) | 3202 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+967.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0807 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3803, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3802, bias $-4.21, sd $36.51 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4450 | 2246 | 55% | 57% |
| 60%-70% | 3996 | 2416 | 65% | 70% |
| 70%-80% | 3235 | 2167 | 75% | 82% |
| 80%-90% | 6429 | 2866 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3786 | 17941 | 0.1543 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3834 (3786 with decision logging, v16+)
- Markets with a signal: 1211
- Alerts attempted: 565 · delivered: 557 · delivery failed: 8
- Simulated fills (quote available, size not verified): 147
- Expired alerts: 410 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 483 markets, would have won 329, +433.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 228 markets, would have won 182, +623.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 516/557 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3921 · valid comparisons: 3617
- Missing/untrusted: 75 sampling gaps (>6s hole or <20 samples), 197 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.51, typical gap $8.16, worst $359.05
- Coinbase would have named the wrong winner: 92/3617 (2.5%)
- Rounds settling within $10 of the target: 370, wrong winner 86 (23%)
- Rounds settling within $25 of the target: 930, wrong winner 92 (10%)
- Rounds settling within $50 of the target: 1657, wrong winner 92 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 555 (goal: 300)
- Simulated paper trades: 147 · no-trade (expired/unconfirmed): 408
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/147 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -153.97 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 565
- Coinbase trade -> we received it: median 994 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1591 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 256/555 | 299 | 0 | +282.11 |
| 10s | 238/555 | 317 | 0 | +228.17 |
| 20s | 201/555 | 354 | 0 | +45.33 |
| 30s | 147/555 | 408 | 0 | -153.97 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 357 · loops: 588958 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
