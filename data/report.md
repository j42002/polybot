# polybot report

Updated 2026-12-20 01:14 UTC | 32173 checkpoints logged | 29768 graded | 6541 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6493 settled rounds observed · 862 alerts (846 delivered) · **225 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 139/6201 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 632
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1574 on 6493 rounds -> model sharper
3. **Simulated profit after fees:** -192.85 on 225 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.42 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 225 trades at the live 0.11 coefficient -212.26 · zero fee -69.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 423/846 · 10s 381/846 · 20s 320/846 · 30s 225/846
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 622 runs, stalls over 5s 60/1026137 loops, longest BTC price gap 1162.7s · checks with no market quote 2296/31901 (book fallback used 11179) · bad close samples 143 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 225/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 225/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 519/845 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 225 tickets at every delay (right 96/225): 5s -279.30 · 10s -284.88 · 20s -278.49 · 30s -192.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 198, of which right 137/198. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5516 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5471 | 65.9% | 65.6% | +0.003 | -0.009 to +0.015 | $+180.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 5479 | 68.0% | 67.8% | +0.002 | -0.011 to +0.014 | $+85.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2697 | 44.1% | 37.9% | +0.061 | +0.045 to +0.078 | $+1657.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1037 | 63.5% | 50.6% | +0.129 | +0.100 to +0.158 | $+1336.17 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2089 -> **model is sharper**

## 3:30 left (5839 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5780 | 65.8% | 64.6% | +0.012 | +0.001 to +0.023 | $+713.46 | PASSES |
| Lean (bet the side BTC is on now) | 5792 | 72.7% | 72.0% | +0.007 | -0.004 to +0.019 | $+427.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3311 | 37.1% | 32.6% | +0.046 | +0.031 to +0.060 | $+1506.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 630 | 63.2% | 51.0% | +0.121 | +0.085 to +0.158 | $+765.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1879 -> **model is sharper**

## 3:00 left (5940 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5853 | 66.2% | 63.7% | +0.024 | +0.014 to +0.035 | $+1424.73 | PASSES |
| Lean (bet the side BTC is on now) | 5867 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+254.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3731 | 31.7% | 27.9% | +0.038 | +0.025 to +0.051 | $+1416.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 216 | 84.3% | 72.2% | +0.120 | +0.071 to +0.169 | $+260.07 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1683 -> **model is sharper**

## 2:00 left (6269 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5848 | 61.8% | 59.4% | +0.024 | +0.015 to +0.034 | $+1421.50 | PASSES |
| Lean (bet the side BTC is on now) | 5768 | 82.3% | 80.1% | +0.022 | +0.012 to +0.031 | $+1259.78 | PASSES |
| Edge (model beats the ask by 3c+) | 4699 | 21.6% | 19.6% | +0.021 | +0.011 to +0.030 | $+973.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 173 | 91.3% | 72.8% | +0.186 | +0.143 to +0.228 | $+320.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1282 vs market 0.1284 -> **model is sharper**

## 1:00 left (6204 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4632 | 49.4% | 46.4% | +0.030 | +0.021 to +0.039 | $+1375.10 | PASSES |
| Lean (bet the side BTC is on now) | 3859 | 86.7% | 81.7% | +0.050 | +0.039 to +0.060 | $+1922.08 | PASSES |
| Edge (model beats the ask by 3c+) | 5466 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1612.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0823 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6507, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6505, bias $-1.71, sd $35.33 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7187 | 3690 | 55% | 57% |
| 60%-70% | 6654 | 4037 | 65% | 70% |
| 70%-80% | 5304 | 3606 | 75% | 83% |
| 80%-90% | 10612 | 4870 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6493 | 29588 | 0.1538 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6541 (6493 with decision logging, v16+)
- Markets with a signal: 1876
- Alerts attempted: 862 · delivered: 846 · delivery failed: 16
- Simulated fills (quote available, size not verified): 225
- Expired alerts: 621 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 771 markets, would have won 532, +750.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 335 markets, would have won 266, +888.02 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 35 markets, would have won 26, +40.93 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 795/846 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6833 · valid comparisons: 6201
- Missing/untrusted: 143 sampling gaps (>6s hole or <20 samples), 451 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.98, typical gap $17.10, worst $559.71
- Coinbase would have named the wrong winner: 139/6201 (2.2%)
- Rounds settling within $10 of the target: 716, wrong winner 128 (18%)
- Rounds settling within $25 of the target: 1750, wrong winner 135 (8%)
- Rounds settling within $50 of the target: 3083, wrong winner 135 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 845 (goal: 300)
- Simulated paper trades: 225 · no-trade (expired/unconfirmed): 620
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 96/225 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -192.85 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 862
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 423/845 | 422 | 0 | +552.58 |
| 10s | 381/845 | 464 | 0 | +466.20 |
| 20s | 320/845 | 525 | 0 | +142.14 |
| 30s | 225/845 | 620 | 0 | -192.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 622 · loops: 1026137 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
