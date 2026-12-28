# polybot report

Updated 2026-12-28 23:55 UTC | 43711 checkpoints logged | 38917 graded | 8876 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8828 settled rounds observed · 1152 alerts (1123 delivered) · **288 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 174/8430 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 875
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1572 on 8828 rounds -> model sharper
3. **Simulated profit after fees:** -330.15 on 288 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.52 to +0.23
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 288 trades at the live 0.11 coefficient -354.70 · zero fee -174.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 572/1123 · 10s 500/1123 · 20s 392/1123 · 30s 288/1123
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 847 runs, stalls over 5s 88/1397301 loops, longest BTC price gap 1162.7s · checks with no market quote 4681/43439 (book fallback used 14232) · bad close samples 188 · undelivered alerts 29 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 288/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 288/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1122 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 288 tickets at every delay (right 119/288): 5s -428.52 · 10s -435.14 · 20s -417.81 · 30s -330.15. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6910 | 66.0% | 65.3% | +0.006 | -0.005 to +0.017 | $+427.47 | NO EDGE |
| Lean (bet the side BTC is on now) | 6921 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+228.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3405 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2206.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1352 | 64.0% | 50.8% | +0.132 | +0.107 to +0.157 | $+1781.55 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2098 -> **model is sharper**

## 3:30 left (7430 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7367 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1161.68 | PASSES |
| Lean (bet the side BTC is on now) | 7382 | 72.5% | 71.7% | +0.007 | -0.002 to +0.017 | $+546.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4173 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+2045.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 837 | 62.6% | 50.9% | +0.117 | +0.085 to +0.149 | $+981.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7644 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7548 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1964.20 | PASSES |
| Lean (bet the side BTC is on now) | 7564 | 75.7% | 75.0% | +0.007 | -0.002 to +0.017 | $+561.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4703 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1789.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 85.6% | 72.1% | +0.135 | +0.093 to +0.177 | $+365.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1685 -> **model is sharper**

## 2:00 left (8445 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7931 | 61.8% | 59.4% | +0.024 | +0.016 to +0.032 | $+1891.38 | PASSES |
| Lean (bet the side BTC is on now) | 7821 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1592.03 | PASSES |
| Edge (model beats the ask by 3c+) | 6280 | 22.4% | 20.1% | +0.024 | +0.015 to +0.032 | $+1482.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 248 | 89.9% | 72.1% | +0.178 | +0.140 to +0.216 | $+441.49 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1311 -> **model is sharper**

## 1:00 left (8440 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6397 | 50.5% | 47.3% | +0.032 | +0.025 to +0.039 | $+2046.97 | PASSES |
| Lean (bet the side BTC is on now) | 5366 | 86.8% | 81.6% | +0.051 | +0.043 to +0.060 | $+2758.42 | PASSES |
| Edge (model beats the ask by 3c+) | 7436 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1986.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0836 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8842, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8840, bias $-1.34, sd $32.08 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9486 | 4886 | 55% | 57% |
| 60%-70% | 8617 | 5299 | 65% | 71% |
| 70%-80% | 6903 | 4756 | 75% | 83% |
| 80%-90% | 13900 | 6501 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8828 | 38737 | 0.1536 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8876 (8828 with decision logging, v16+)
- Markets with a signal: 2481
- Alerts attempted: 1152 · delivered: 1123 · delivery failed: 29
- Simulated fills (quote available, size not verified): 288
- Expired alerts: 835 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 993 markets, would have won 686, +957.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 438 markets, would have won 351, +1177.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 57 markets, would have won 47, +105.27 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1068/1123 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9305 · valid comparisons: 8430
- Missing/untrusted: 188 sampling gaps (>6s hole or <20 samples), 649 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.77, worst $559.71
- Coinbase would have named the wrong winner: 174/8430 (2.1%)
- Rounds settling within $10 of the target: 1073, wrong winner 163 (15%)
- Rounds settling within $25 of the target: 2595, wrong winner 170 (7%)
- Rounds settling within $50 of the target: 4484, wrong winner 170 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1122 (goal: 300)
- Simulated paper trades: 288 · no-trade (expired/unconfirmed): 834
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 119/288 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -330.15 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1152
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 572/1122 | 550 | 0 | +676.10 |
| 10s | 500/1122 | 622 | 0 | +490.82 |
| 20s | 392/1122 | 730 | 0 | +2.16 |
| 30s | 288/1122 | 834 | 0 | -330.15 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 847 · loops: 1397301 · loops over 5s: 88 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
