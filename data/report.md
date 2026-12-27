# polybot report

Updated 2026-12-27 21:14 UTC | 42300 checkpoints logged | 38037 graded | 8594 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8546 settled rounds observed · 1138 alerts (1110 delivered) · **284 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 169/8160 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 838
2. **Model vs market accuracy (Brier, lower is better):** model 0.1541 vs market 0.1577 on 8546 rounds -> model sharper
3. **Simulated profit after fees:** -311.49 on 284 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 284 trades at the live 0.11 coefficient -335.65 · zero fee -158.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 564/1110 · 10s 493/1110 · 20s 388/1110 · 30s 284/1110
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 819 runs, stalls over 5s 84/1351111 loops, longest BTC price gap 1162.7s · checks with no market quote 4154/42028 (book fallback used 14099) · bad close samples 182 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 284/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 284/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 683/1109 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 284 tickets at every delay (right 118/284): 5s -409.99 · 10s -416.59 · 20s -399.26 · 30s -311.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 280, of which right 192/280. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6867 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6820 | 66.0% | 65.3% | +0.006 | -0.004 to +0.017 | $+434.28 | NO EDGE |
| Lean (bet the side BTC is on now) | 6830 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+189.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3368 | 45.2% | 38.6% | +0.066 | +0.051 to +0.082 | $+2236.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1336 | 64.1% | 50.8% | +0.134 | +0.108 to +0.159 | $+1786.08 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2043 vs market 0.2104 -> **model is sharper**

## 3:30 left (7311 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7248 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1211.85 | PASSES |
| Lean (bet the side BTC is on now) | 7263 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+556.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4120 | 38.2% | 33.4% | +0.049 | +0.036 to +0.062 | $+2009.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 828 | 62.6% | 50.8% | +0.117 | +0.085 to +0.149 | $+971.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1890 -> **model is sharper**

## 3:00 left (7504 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7410 | 66.0% | 63.4% | +0.026 | +0.016 to +0.035 | $+1904.80 | PASSES |
| Lean (bet the side BTC is on now) | 7426 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+528.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4618 | 32.2% | 28.4% | +0.037 | +0.026 to +0.049 | $+1715.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 268 | 85.4% | 72.1% | +0.134 | +0.091 to +0.176 | $+358.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1667 vs market 0.1689 -> **model is sharper**

## 2:00 left (8189 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7696 | 61.9% | 59.4% | +0.024 | +0.016 to +0.032 | $+1867.16 | PASSES |
| Lean (bet the side BTC is on now) | 7591 | 81.7% | 79.6% | +0.020 | +0.012 to +0.029 | $+1550.19 | PASSES |
| Edge (model beats the ask by 3c+) | 6082 | 22.4% | 20.2% | +0.023 | +0.014 to +0.031 | $+1374.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 238 | 89.9% | 72.3% | +0.176 | +0.138 to +0.215 | $+419.76 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1309 vs market 0.1312 -> **model is sharper**

## 1:00 left (8166 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6190 | 50.5% | 47.4% | +0.031 | +0.024 to +0.039 | $+1941.17 | PASSES |
| Lean (bet the side BTC is on now) | 5197 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2653.61 | PASSES |
| Edge (model beats the ask by 3c+) | 7187 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1933.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0837 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8560, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8558, bias $-1.34, sd $32.46 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9330 | 4787 | 55% | 57% |
| 60%-70% | 8459 | 5185 | 65% | 71% |
| 70%-80% | 6744 | 4637 | 75% | 83% |
| 80%-90% | 13493 | 6297 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8546 | 37857 | 0.1541 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8594 (8546 with decision logging, v16+)
- Markets with a signal: 2444
- Alerts attempted: 1138 · delivered: 1110 · delivery failed: 28
- Simulated fills (quote available, size not verified): 284
- Expired alerts: 826 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 977 markets, would have won 673, +930.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 432 markets, would have won 346, +1166.06 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 55 markets, would have won 45, +98.21 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1055/1110 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8998 · valid comparisons: 8160
- Missing/untrusted: 182 sampling gaps (>6s hole or <20 samples), 618 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $15.00, worst $559.71
- Coinbase would have named the wrong winner: 169/8160 (2.1%)
- Rounds settling within $10 of the target: 1031, wrong winner 158 (15%)
- Rounds settling within $25 of the target: 2500, wrong winner 165 (7%)
- Rounds settling within $50 of the target: 4317, wrong winner 165 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1109 (goal: 300)
- Simulated paper trades: 284 · no-trade (expired/unconfirmed): 825
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/284 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -311.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1138
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 564/1109 | 545 | 0 | +691.01 |
| 10s | 493/1109 | 616 | 0 | +495.27 |
| 20s | 388/1109 | 721 | 0 | +20.71 |
| 30s | 284/1109 | 825 | 0 | -311.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 819 · loops: 1351111 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
