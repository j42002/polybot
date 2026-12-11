# polybot report

Updated 2026-12-11 05:33 UTC | 20899 checkpoints logged | 19988 graded | 4250 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4202 settled rounds observed · 636 alerts (628 delivered) · **161 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/4016 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 367
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1576 on 4202 rounds -> model sharper
3. **Simulated profit after fees:** -176.36 on 161 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.90 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 161 trades at the live 0.11 coefficient -190.21 · zero fee -88.84. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 281/628 · 10s 260/628 · 20s 222/628 · 30s 161/628
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 399 runs, stalls over 5s 35/658254 loops, longest BTC price gap 21.8s · checks with no market quote 797/20627 (book fallback used 7771) · bad close samples 84 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 161/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 161/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 383/626 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 161 tickets at every delay (right 68/161): 5s -211.97 · 10s -219.76 · 20s -210.43 · 30s -176.36. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 119, of which right 83/119. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3802 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3764 | 66.2% | 65.4% | +0.008 | -0.007 to +0.022 | $+288.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 3767 | 68.0% | 67.7% | +0.004 | -0.011 to +0.018 | $+141.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1916 | 45.1% | 38.1% | +0.070 | +0.050 to +0.090 | $+1344.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 759 | 63.5% | 50.6% | +0.129 | +0.096 to +0.163 | $+981.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2110 -> **model is sharper**

## 3:30 left (4027 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3977 | 66.5% | 64.3% | +0.021 | +0.008 to +0.035 | $+842.96 | PASSES |
| Lean (bet the side BTC is on now) | 3983 | 72.9% | 71.8% | +0.012 | -0.002 to +0.025 | $+461.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2317 | 37.9% | 32.9% | +0.050 | +0.033 to +0.067 | $+1166.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 453 | 63.1% | 51.4% | +0.117 | +0.074 to +0.160 | $+531.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1870 -> **model is sharper**

## 3:00 left (4059 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3990 | 67.1% | 63.6% | +0.035 | +0.022 to +0.047 | $+1377.58 | PASSES |
| Lean (bet the side BTC is on now) | 3994 | 76.2% | 75.4% | +0.009 | -0.004 to +0.022 | $+354.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2575 | 32.0% | 28.1% | +0.039 | +0.024 to +0.054 | $+1004.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 155 | 87.7% | 72.3% | +0.155 | +0.102 to +0.207 | $+239.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1637 vs market 0.1666 -> **model is sharper**

## 2:00 left (4075 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3767 | 61.7% | 59.4% | +0.023 | +0.011 to +0.034 | $+849.26 | PASSES |
| Lean (bet the side BTC is on now) | 3698 | 82.6% | 80.3% | +0.023 | +0.011 to +0.034 | $+845.97 | PASSES |
| Edge (model beats the ask by 3c+) | 3062 | 20.4% | 19.1% | +0.013 | +0.002 to +0.025 | $+406.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 89.9% | 73.0% | +0.169 | +0.109 to +0.229 | $+167.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1263 vs market 0.1253 -> **market is sharper**

## 1:00 left (4025 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2959 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+1000.65 | PASSES |
| Lean (bet the side BTC is on now) | 2419 | 86.7% | 81.3% | +0.054 | +0.041 to +0.067 | $+1310.53 | PASSES |
| Edge (model beats the ask by 3c+) | 3548 | 14.5% | 11.6% | +0.029 | +0.021 to +0.037 | $+1022.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0801 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4219, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4218, bias $-3.91, sd $35.67 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4911 | 2493 | 55% | 57% |
| 60%-70% | 4421 | 2679 | 65% | 71% |
| 70%-80% | 3576 | 2403 | 75% | 83% |
| 80%-90% | 7069 | 3171 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4202 | 19808 | 0.1536 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4250 (4202 with decision logging, v16+)
- Markets with a signal: 1335
- Alerts attempted: 636 · delivered: 628 · delivery failed: 8
- Simulated fills (quote available, size not verified): 161
- Expired alerts: 467 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 523 markets, would have won 358, +490.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 244 markets, would have won 195, +669.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 581/628 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4383 · valid comparisons: 4016
- Missing/untrusted: 84 sampling gaps (>6s hole or <20 samples), 247 not settled yet, 36 without a published settlement price
- Coinbase minus settlement: bias $-2.95, typical gap $8.00, worst $359.05
- Coinbase would have named the wrong winner: 96/4016 (2.4%)
- Rounds settling within $10 of the target: 415, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1020, wrong winner 96 (9%)
- Rounds settling within $50 of the target: 1822, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 626 (goal: 300)
- Simulated paper trades: 161 · no-trade (expired/unconfirmed): 465
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 68/161 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -176.36 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 636
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 280/626 | 346 | 0 | +274.23 |
| 10s | 259/626 | 367 | 0 | +223.01 |
| 20s | 222/626 | 404 | 0 | +35.44 |
| 30s | 161/626 | 465 | 0 | -176.36 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 399 · loops: 658254 · loops over 5s: 35 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
