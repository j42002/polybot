# polybot report

Updated 2026-12-05 12:58 UTC | 13494 checkpoints logged | 13000 graded | 2752 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2704 settled rounds observed · 417 alerts (411 delivered) · **119 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 81/2613 valid rounds (3.1%) where Coinbase points at the wrong winner · missing 187
2. **Model vs market accuracy (Brier, lower is better):** model 0.1556 vs market 0.1584 on 2704 rounds -> model sharper
3. **Simulated profit after fees:** -178.34 on 119 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.56 to +0.56
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 119 trades at the live 0.11 coefficient -188.51 · zero fee -114.01. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 202/411 · 10s 190/411 · 20s 163/411 · 30s 119/411
5. **Max drawdown:** -226.47
6. **Loop health and missing data:** 255 runs, stalls over 5s 20/420686 loops, longest BTC price gap 21.8s · checks with no market quote 399/13222 (book fallback used 5293) · bad close samples 53 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 119/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 119/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 245/411 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 119 tickets at every delay (right 49/119): 5s -189.96 · 10s -195.16 · 20s -184.78 · 30s -178.34. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 83, of which right 57/83. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2479 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2467 | 66.9% | 65.5% | +0.015 | -0.003 to +0.033 | $+361.55 | NO EDGE |
| Lean (bet the side BTC is on now) | 2470 | 68.0% | 67.8% | +0.003 | -0.015 to +0.021 | $+63.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1281 | 45.6% | 39.1% | +0.065 | +0.040 to +0.089 | $+830.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 534 | 62.5% | 50.9% | +0.117 | +0.076 to +0.157 | $+622.83 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2102 -> **model is sharper**

## 3:30 left (2625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2604 | 65.7% | 64.3% | +0.014 | -0.002 to +0.031 | $+371.00 | NO EDGE |
| Lean (bet the side BTC is on now) | 2610 | 72.6% | 71.7% | +0.009 | -0.007 to +0.026 | $+237.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1532 | 37.5% | 33.3% | +0.041 | +0.020 to +0.063 | $+634.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 296 | 59.8% | 50.8% | +0.090 | +0.036 to +0.145 | $+267.06 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1879 -> **model is sharper**

## 3:00 left (2646 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2613 | 67.5% | 64.0% | +0.036 | +0.020 to +0.051 | $+927.93 | PASSES |
| Lean (bet the side BTC is on now) | 2616 | 76.0% | 75.3% | +0.007 | -0.009 to +0.022 | $+179.38 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1696 | 31.9% | 28.7% | +0.032 | +0.013 to +0.050 | $+535.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 118 | 86.4% | 71.9% | +0.146 | +0.083 to +0.209 | $+171.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1661 -> **model is sharper**

## 2:00 left (2644 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2454 | 60.8% | 59.5% | +0.013 | -0.001 to +0.027 | $+323.01 | NO EDGE |
| Lean (bet the side BTC is on now) | 2407 | 81.7% | 80.4% | +0.013 | -0.002 to +0.028 | $+312.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2000 | 20.6% | 19.5% | +0.011 | -0.003 to +0.026 | $+225.76 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 71 | 87.3% | 72.3% | +0.151 | +0.072 to +0.229 | $+106.98 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1291 vs market 0.1278 -> **market is sharper**

## 1:00 left (2606 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1909 | 49.0% | 46.2% | +0.029 | +0.015 to +0.042 | $+544.74 | PASSES |
| Lean (bet the side BTC is on now) | 1572 | 85.9% | 81.5% | +0.044 | +0.027 to +0.060 | $+687.76 | PASSES |
| Edge (model beats the ask by 3c+) | 2319 | 14.4% | 11.7% | +0.027 | +0.017 to +0.038 | $+634.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0848 vs market 0.0896 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2747, bias $-0.01, sd $0.31 (set BASIS_SD near 0)
- spot at open: n=2746, bias $-4.84, sd $38.90 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3129 | 1589 | 55% | 57% |
| 60%-70% | 2858 | 1725 | 65% | 71% |
| 70%-80% | 2361 | 1567 | 75% | 81% |
| 80%-90% | 4641 | 2054 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2704 | 12820 | 0.1556 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2752 (2704 with decision logging, v16+)
- Markets with a signal: 920
- Alerts attempted: 417 · delivered: 411 · delivery failed: 6
- Simulated fills (quote available, size not verified): 119
- Expired alerts: 292 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 364 markets, would have won 240, +239.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 186 markets, would have won 145, +478.80 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 1 markets, would have won 1, +2.13 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 374/411 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2800 · valid comparisons: 2613
- Missing/untrusted: 53 sampling gaps (>6s hole or <20 samples), 126 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.69, typical gap $9.04, worst $359.05
- Coinbase would have named the wrong winner: 81/2613 (3.1%)
- Rounds settling within $10 of the target: 296, wrong winner 75 (25%)
- Rounds settling within $25 of the target: 737, wrong winner 81 (11%)
- Rounds settling within $50 of the target: 1283, wrong winner 81 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 411 (goal: 300)
- Simulated paper trades: 119 · no-trade (expired/unconfirmed): 292
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 49/119 = 41% vs break-even 45.3% (price paid + fee)
- Paper P&L after fees: -178.34 at $10 a trade · max drawdown: -226.47

## Ticket speed (measured, not assumed)

- Tickets: 417
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1577 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 202/411 | 209 | 0 | +128.50 |
| 10s | 190/411 | 221 | 0 | +96.76 |
| 20s | 163/411 | 248 | 0 | -4.08 |
| 30s | 119/411 | 292 | 0 | -178.34 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 255 · loops: 420686 · loops over 5s: 20 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
