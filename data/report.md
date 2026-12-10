# polybot report

Updated 2026-12-10 19:07 UTC | 20326 checkpoints logged | 19564 graded | 4140 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4092 settled rounds observed · 625 alerts (617 delivered) · **157 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3909 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 353
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1580 on 4092 rounds -> model sharper
3. **Simulated profit after fees:** -177.44 on 157 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 157 trades at the live 0.11 coefficient -190.95 · zero fee -92.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 274/617 · 10s 254/617 · 20s 217/617 · 30s 158/617
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 388 runs, stalls over 5s 33/640107 loops, longest BTC price gap 21.8s · checks with no market quote 647/20054 (book fallback used 7655) · bad close samples 81 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 157/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 157/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 377/615 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 157 tickets at every delay (right 66/157): 5s -216.50 · 10s -224.29 · 20s -211.61 · 30s -177.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3737 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3700 | 66.2% | 65.4% | +0.008 | -0.007 to +0.023 | $+300.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 3703 | 68.0% | 67.6% | +0.004 | -0.011 to +0.018 | $+132.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1883 | 44.9% | 38.2% | +0.067 | +0.047 to +0.087 | $+1262.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 748 | 63.2% | 50.6% | +0.127 | +0.093 to +0.161 | $+947.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2108 -> **model is sharper**

## 3:30 left (3952 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3904 | 66.5% | 64.3% | +0.022 | +0.009 to +0.036 | $+859.55 | PASSES |
| Lean (bet the side BTC is on now) | 3910 | 72.9% | 71.7% | +0.012 | -0.002 to +0.025 | $+459.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2271 | 38.0% | 32.9% | +0.051 | +0.034 to +0.068 | $+1154.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 439 | 63.3% | 51.4% | +0.119 | +0.076 to +0.163 | $+524.04 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1870 -> **model is sharper**

## 3:00 left (3976 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3909 | 66.9% | 63.6% | +0.033 | +0.020 to +0.046 | $+1295.48 | PASSES |
| Lean (bet the side BTC is on now) | 3913 | 76.2% | 75.3% | +0.008 | -0.005 to +0.021 | $+319.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2528 | 32.0% | 28.2% | +0.038 | +0.023 to +0.054 | $+970.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1668 -> **model is sharper**

## 2:00 left (3978 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3676 | 61.5% | 59.3% | +0.022 | +0.011 to +0.034 | $+821.96 | PASSES |
| Lean (bet the side BTC is on now) | 3608 | 82.3% | 80.2% | +0.021 | +0.009 to +0.032 | $+747.58 | PASSES |
| Edge (model beats the ask by 3c+) | 2994 | 20.4% | 19.1% | +0.013 | +0.001 to +0.025 | $+389.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1259 -> **market is sharper**

## 1:00 left (3921 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2885 | 49.3% | 45.9% | +0.034 | +0.023 to +0.045 | $+986.39 | PASSES |
| Lean (bet the side BTC is on now) | 2362 | 86.6% | 81.2% | +0.054 | +0.040 to +0.067 | $+1266.49 | PASSES |
| Edge (model beats the ask by 3c+) | 3461 | 14.7% | 11.8% | +0.029 | +0.021 to +0.038 | $+1010.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4109, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4108, bias $-4.00, sd $35.99 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4823 | 2443 | 55% | 57% |
| 60%-70% | 4342 | 2626 | 65% | 71% |
| 70%-80% | 3505 | 2350 | 75% | 83% |
| 80%-90% | 6883 | 3080 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4092 | 19384 | 0.1541 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4140 (4092 with decision logging, v16+)
- Markets with a signal: 1309
- Alerts attempted: 625 · delivered: 617 · delivery failed: 8
- Simulated fills (quote available, size not verified): 158
- Expired alerts: 459 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 513 markets, would have won 352, +483.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 238 markets, would have won 189, +641.15 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 570/617 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4262 · valid comparisons: 3909
- Missing/untrusted: 81 sampling gaps (>6s hole or <20 samples), 240 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.09, typical gap $8.04, worst $359.05
- Coinbase would have named the wrong winner: 96/3909 (2.5%)
- Rounds settling within $10 of the target: 404, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 997, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1774, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 615 (goal: 300)
- Simulated paper trades: 157 · no-trade (expired/unconfirmed): 458
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 66/157 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -177.44 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 625
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 273/615 | 342 | 0 | +266.60 |
| 10s | 253/615 | 362 | 0 | +205.05 |
| 20s | 216/615 | 399 | 0 | +20.83 |
| 30s | 157/615 | 458 | 0 | -177.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 388 · loops: 640107 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
