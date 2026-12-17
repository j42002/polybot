# polybot report

Updated 2026-12-17 04:49 UTC | 28637 checkpoints logged | 27319 graded | 5827 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5779 settled rounds observed · 807 alerts (791 delivered) · **208 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5517 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 526
2. **Model vs market accuracy (Brier, lower is better):** model 0.1549 vs market 0.1586 on 5779 rounds -> model sharper
3. **Simulated profit after fees:** -124.33 on 208 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.22 to +1.02
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 208 trades at the live 0.11 coefficient -142.25 · zero fee -10.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 393/791 · 10s 357/791 · 20s 303/791 · 30s 209/791
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 550 runs, stalls over 5s 54/907350 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28365 (book fallback used 10807) · bad close samples 116 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 208/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 208/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 485/790 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 209 tickets at every delay (right 92/209): 5s -193.68 · 10s -199.85 · 20s -193.46 · 30s -124.33. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 184, of which right 128/184. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5216 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5176 | 66.1% | 65.7% | +0.003 | -0.009 to +0.016 | $+161.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 5179 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-10.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2549 | 44.3% | 37.8% | +0.065 | +0.048 to +0.082 | $+1659.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 967 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1294.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2096 -> **model is sharper**

## 3:30 left (5482 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5429 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+712.67 | PASSES |
| Lean (bet the side BTC is on now) | 5435 | 72.6% | 72.0% | +0.005 | -0.006 to +0.017 | $+297.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3113 | 36.8% | 32.3% | +0.045 | +0.030 to +0.059 | $+1391.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 583 | 62.8% | 51.1% | +0.117 | +0.079 to +0.155 | $+680.39 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1881 -> **model is sharper**

## 3:00 left (5534 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5453 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1356.20 | PASSES |
| Lean (bet the side BTC is on now) | 5461 | 75.8% | 75.3% | +0.005 | -0.006 to +0.015 | $+252.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3474 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1380.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 200 | 84.0% | 72.1% | +0.119 | +0.067 to +0.170 | $+237.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1688 -> **model is sharper**

## 2:00 left (5569 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5192 | 62.0% | 59.8% | +0.022 | +0.012 to +0.032 | $+1140.59 | PASSES |
| Lean (bet the side BTC is on now) | 5107 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1107.66 | PASSES |
| Edge (model beats the ask by 3c+) | 4165 | 21.2% | 19.4% | +0.019 | +0.009 to +0.029 | $+779.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 147 | 92.5% | 72.9% | +0.197 | +0.153 to +0.240 | $+288.86 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1280 vs market 0.1280 -> **model is sharper**

## 1:00 left (5518 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4104 | 49.4% | 46.6% | +0.028 | +0.019 to +0.038 | $+1157.68 | PASSES |
| Lean (bet the side BTC is on now) | 3403 | 86.9% | 81.9% | +0.049 | +0.038 to +0.061 | $+1678.54 | PASSES |
| Edge (model beats the ask by 3c+) | 4864 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1459.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5793, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5792, bias $-2.77, sd $32.35 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6679 | 3402 | 55% | 57% |
| 60%-70% | 6182 | 3711 | 65% | 70% |
| 70%-80% | 4896 | 3305 | 75% | 83% |
| 80%-90% | 9551 | 4349 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5779 | 27139 | 0.1549 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5827 (5779 with decision logging, v16+)
- Markets with a signal: 1732
- Alerts attempted: 807 · delivered: 791 · delivery failed: 16
- Simulated fills (quote available, size not verified): 209
- Expired alerts: 582 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 711 markets, would have won 488, +687.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 299 markets, would have won 242, +835.91 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 740/791 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6043 · valid comparisons: 5517
- Missing/untrusted: 116 sampling gaps (>6s hole or <20 samples), 372 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.30, worst $359.05
- Coinbase would have named the wrong winner: 124/5517 (2.2%)
- Rounds settling within $10 of the target: 620, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1516, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2685, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 789 (goal: 300)
- Simulated paper trades: 208 · no-trade (expired/unconfirmed): 581
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/208 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -124.33 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 807
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 392/789 | 397 | 0 | +608.18 |
| 10s | 356/789 | 433 | 0 | +513.09 |
| 20s | 302/789 | 487 | 0 | +237.79 |
| 30s | 208/789 | 581 | 0 | -124.33 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 550 · loops: 907350 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
