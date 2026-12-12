# polybot report

Updated 2026-12-12 13:48 UTC | 22623 checkpoints logged | 21452 graded | 4597 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4549 settled rounds observed · 675 alerts (665 delivered) · **173 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 104/4350 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 407
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1580 on 4549 rounds -> model sharper
3. **Simulated profit after fees:** -145.62 on 173 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.59 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 173 trades at the live 0.11 coefficient -160.48 · zero fee -51.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 302/665 · 10s 280/665 · 20s 238/665 · 30s 174/665
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 433 runs, stalls over 5s 40/714340 loops, longest BTC price gap 21.8s · checks with no market quote 1060/22351 (book fallback used 8308) · bad close samples 91 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 173/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 173/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 407/663 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 173 tickets at every delay (right 75/173): 5s -184.78 · 10s -190.91 · 20s -182.51 · 30s -145.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 128, of which right 90/128. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4049 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4009 | 65.8% | 65.6% | +0.003 | -0.012 to +0.017 | $+108.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 4012 | 67.8% | 67.8% | +0.001 | -0.014 to +0.015 | $+25.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2039 | 44.9% | 38.0% | +0.069 | +0.050 to +0.089 | $+1415.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 798 | 63.3% | 50.5% | +0.128 | +0.095 to +0.161 | $+1018.85 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2113 -> **model is sharper**

## 3:30 left (4301 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4249 | 66.4% | 64.4% | +0.020 | +0.007 to +0.033 | $+866.77 | PASSES |
| Lean (bet the side BTC is on now) | 4255 | 72.6% | 71.8% | +0.008 | -0.005 to +0.021 | $+356.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2457 | 37.8% | 32.8% | +0.050 | +0.033 to +0.066 | $+1222.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 481 | 62.8% | 51.5% | +0.113 | +0.071 to +0.155 | $+543.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1835 vs market 0.1878 -> **model is sharper**

## 3:00 left (4352 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4277 | 66.7% | 63.5% | +0.032 | +0.020 to +0.044 | $+1360.08 | PASSES |
| Lean (bet the side BTC is on now) | 4283 | 75.9% | 75.3% | +0.006 | -0.006 to +0.018 | $+250.09 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2749 | 32.2% | 28.1% | +0.041 | +0.026 to +0.055 | $+1120.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 163 | 85.9% | 72.1% | +0.138 | +0.083 to +0.192 | $+224.27 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1678 -> **model is sharper**

## 2:00 left (4396 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4074 | 61.8% | 59.5% | +0.023 | +0.012 to +0.034 | $+937.09 | PASSES |
| Lean (bet the side BTC is on now) | 4002 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+961.02 | PASSES |
| Edge (model beats the ask by 3c+) | 3288 | 20.9% | 19.2% | +0.017 | +0.006 to +0.029 | $+572.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 108 | 90.7% | 73.2% | +0.176 | +0.121 to +0.231 | $+189.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1266 vs market 0.1265 -> **market is sharper**

## 1:00 left (4354 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3212 | 49.3% | 46.0% | +0.032 | +0.022 to +0.043 | $+1038.26 | PASSES |
| Lean (bet the side BTC is on now) | 2636 | 87.1% | 81.5% | +0.056 | +0.044 to +0.069 | $+1486.06 | PASSES |
| Edge (model beats the ask by 3c+) | 3840 | 14.5% | 11.7% | +0.028 | +0.020 to +0.036 | $+1090.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0800 vs market 0.0875 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4563, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4562, bias $-3.53, sd $34.69 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5235 | 2672 | 55% | 57% |
| 60%-70% | 4763 | 2881 | 65% | 71% |
| 70%-80% | 3850 | 2587 | 75% | 83% |
| 80%-90% | 7593 | 3438 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4549 | 21272 | 0.1539 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4597 (4549 with decision logging, v16+)
- Markets with a signal: 1410
- Alerts attempted: 675 · delivered: 665 · delivery failed: 10
- Simulated fills (quote available, size not verified): 174
- Expired alerts: 491 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 556 markets, would have won 376, +479.53 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 251 markets, would have won 201, +694.89 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 617/665 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4757 · valid comparisons: 4350
- Missing/untrusted: 91 sampling gaps (>6s hole or <20 samples), 278 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.55, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 104/4350 (2.4%)
- Rounds settling within $10 of the target: 458, wrong winner 98 (21%)
- Rounds settling within $25 of the target: 1136, wrong winner 104 (9%)
- Rounds settling within $50 of the target: 2029, wrong winner 104 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 663 (goal: 300)
- Simulated paper trades: 173 · no-trade (expired/unconfirmed): 490
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 75/173 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -145.62 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 675
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 301/663 | 362 | 0 | +359.09 |
| 10s | 279/663 | 384 | 0 | +319.95 |
| 20s | 237/663 | 426 | 0 | +98.16 |
| 30s | 173/663 | 490 | 0 | -145.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 433 · loops: 714340 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
