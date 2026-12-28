# polybot report

Updated 2026-12-28 03:55 UTC | 42614 checkpoints logged | 38258 graded | 8657 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8609 settled rounds observed · 1143 alerts (1115 delivered) · **284 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 169/8220 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 855
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1575 on 8609 rounds -> model sharper
3. **Simulated profit after fees:** -311.49 on 284 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 284 trades at the live 0.11 coefficient -335.65 · zero fee -158.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 567/1115 · 10s 495/1115 · 20s 388/1115 · 30s 284/1115
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 826 runs, stalls over 5s 86/1362657 loops, longest BTC price gap 1162.7s · checks with no market quote 4247/42342 (book fallback used 14130) · bad close samples 183 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 284/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 284/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 685/1114 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 284 tickets at every delay (right 118/284): 5s -409.99 · 10s -416.59 · 20s -399.26 · 30s -311.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 283, of which right 193/283. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6896 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6849 | 66.0% | 65.3% | +0.006 | -0.004 to +0.017 | $+433.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 6859 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+216.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3381 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2226.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1342 | 64.2% | 50.8% | +0.134 | +0.108 to +0.159 | $+1792.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2102 -> **model is sharper**

## 3:30 left (7345 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7282 | 65.9% | 64.2% | +0.016 | +0.007 to +0.026 | $+1201.11 | PASSES |
| Lean (bet the side BTC is on now) | 7297 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+567.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4138 | 38.2% | 33.4% | +0.049 | +0.036 to +0.062 | $+2015.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 831 | 62.6% | 50.9% | +0.117 | +0.085 to +0.149 | $+974.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7542 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7447 | 66.0% | 63.4% | +0.026 | +0.017 to +0.035 | $+1939.47 | PASSES |
| Lean (bet the side BTC is on now) | 7463 | 75.7% | 74.9% | +0.007 | -0.002 to +0.017 | $+542.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4646 | 32.1% | 28.4% | +0.037 | +0.026 to +0.048 | $+1721.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 269 | 85.5% | 72.1% | +0.134 | +0.092 to +0.176 | $+360.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1687 -> **model is sharper**

## 2:00 left (8248 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7750 | 61.9% | 59.5% | +0.024 | +0.016 to +0.032 | $+1850.03 | PASSES |
| Lean (bet the side BTC is on now) | 7645 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1588.83 | PASSES |
| Edge (model beats the ask by 3c+) | 6125 | 22.4% | 20.1% | +0.023 | +0.015 to +0.031 | $+1411.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 242 | 90.1% | 72.2% | +0.178 | +0.140 to +0.216 | $+431.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1311 -> **model is sharper**

## 1:00 left (8227 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6236 | 50.5% | 47.3% | +0.031 | +0.024 to +0.039 | $+1963.31 | PASSES |
| Lean (bet the side BTC is on now) | 5230 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2671.27 | PASSES |
| Edge (model beats the ask by 3c+) | 7242 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1952.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0836 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8623, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8621, bias $-1.36, sd $32.39 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9360 | 4807 | 55% | 57% |
| 60%-70% | 8497 | 5212 | 65% | 71% |
| 70%-80% | 6793 | 4671 | 75% | 83% |
| 80%-90% | 13597 | 6349 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8609 | 38078 | 0.1539 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8657 (8609 with decision logging, v16+)
- Markets with a signal: 2457
- Alerts attempted: 1143 · delivered: 1115 · delivery failed: 28
- Simulated fills (quote available, size not verified): 284
- Expired alerts: 831 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 983 markets, would have won 679, +949.44 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 434 markets, would have won 348, +1172.63 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 56 markets, would have won 46, +101.88 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1060/1115 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9075 · valid comparisons: 8220
- Missing/untrusted: 183 sampling gaps (>6s hole or <20 samples), 634 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.95, worst $559.71
- Coinbase would have named the wrong winner: 169/8220 (2.1%)
- Rounds settling within $10 of the target: 1036, wrong winner 158 (15%)
- Rounds settling within $25 of the target: 2514, wrong winner 165 (7%)
- Rounds settling within $50 of the target: 4348, wrong winner 165 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1114 (goal: 300)
- Simulated paper trades: 284 · no-trade (expired/unconfirmed): 830
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/284 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -311.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1143
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 567/1114 | 547 | 0 | +685.86 |
| 10s | 495/1114 | 619 | 0 | +500.60 |
| 20s | 388/1114 | 726 | 0 | +20.71 |
| 30s | 284/1114 | 830 | 0 | -311.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 826 · loops: 1362657 · loops over 5s: 86 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
