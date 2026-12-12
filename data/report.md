# polybot report

Updated 2026-12-12 19:29 UTC | 22939 checkpoints logged | 21750 graded | 4661 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4613 settled rounds observed · 682 alerts (672 delivered) · **175 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 106/4412 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 411
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1584 on 4613 rounds -> model sharper
3. **Simulated profit after fees:** -166.78 on 175 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.69 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 175 trades at the live 0.11 coefficient -181.83 · zero fee -71.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 307/672 · 10s 284/672 · 20s 241/672 · 30s 175/672
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 439 runs, stalls over 5s 40/724240 loops, longest BTC price gap 21.8s · checks with no market quote 1076/22667 (book fallback used 8424) · bad close samples 92 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 175/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 175/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 410/671 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 175 tickets at every delay (right 75/175): 5s -205.89 · 10s -212.02 · 20s -203.62 · 30s -166.78. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 132, of which right 91/132. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4106 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4066 | 65.8% | 65.5% | +0.003 | -0.011 to +0.017 | $+109.07 | NO EDGE |
| Lean (bet the side BTC is on now) | 4069 | 67.8% | 67.7% | +0.001 | -0.013 to +0.015 | $+31.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2058 | 44.9% | 38.0% | +0.069 | +0.050 to +0.089 | $+1427.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 806 | 63.3% | 50.5% | +0.128 | +0.095 to +0.160 | $+1028.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2113 -> **model is sharper**

## 3:30 left (4361 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4309 | 66.3% | 64.4% | +0.019 | +0.006 to +0.032 | $+831.67 | PASSES |
| Lean (bet the side BTC is on now) | 4315 | 72.4% | 71.8% | +0.006 | -0.006 to +0.019 | $+279.55 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2491 | 37.9% | 32.8% | +0.050 | +0.034 to +0.067 | $+1257.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 488 | 62.7% | 51.5% | +0.112 | +0.071 to +0.154 | $+548.63 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1884 -> **model is sharper**

## 3:00 left (4411 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4336 | 66.5% | 63.5% | +0.030 | +0.018 to +0.042 | $+1307.83 | PASSES |
| Lean (bet the side BTC is on now) | 4342 | 75.7% | 75.3% | +0.004 | -0.008 to +0.016 | $+161.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2788 | 32.3% | 28.1% | +0.042 | +0.028 to +0.057 | $+1180.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 166 | 85.5% | 72.1% | +0.135 | +0.080 to +0.189 | $+223.38 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1686 -> **model is sharper**

## 2:00 left (4457 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4134 | 61.8% | 59.4% | +0.023 | +0.012 to +0.034 | $+957.40 | PASSES |
| Lean (bet the side BTC is on now) | 4061 | 82.6% | 80.3% | +0.024 | +0.013 to +0.035 | $+959.78 | PASSES |
| Edge (model beats the ask by 3c+) | 3331 | 21.0% | 19.3% | +0.017 | +0.006 to +0.028 | $+569.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 112 | 91.1% | 73.2% | +0.179 | +0.125 to +0.232 | $+200.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1268 vs market 0.1267 -> **market is sharper**

## 1:00 left (4415 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3263 | 49.4% | 46.1% | +0.032 | +0.022 to +0.043 | $+1056.13 | PASSES |
| Lean (bet the side BTC is on now) | 2683 | 87.1% | 81.6% | +0.055 | +0.043 to +0.068 | $+1478.34 | PASSES |
| Edge (model beats the ask by 3c+) | 3891 | 14.5% | 11.7% | +0.029 | +0.021 to +0.037 | $+1111.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0803 vs market 0.0878 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4627, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4626, bias $-3.43, sd $34.52 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5322 | 2712 | 55% | 57% |
| 60%-70% | 4833 | 2922 | 65% | 70% |
| 70%-80% | 3902 | 2624 | 75% | 83% |
| 80%-90% | 7682 | 3484 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4613 | 21570 | 0.1543 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4661 (4613 with decision logging, v16+)
- Markets with a signal: 1429
- Alerts attempted: 682 · delivered: 672 · delivery failed: 10
- Simulated fills (quote available, size not verified): 175
- Expired alerts: 497 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 567 markets, would have won 385, +501.26 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 253 markets, would have won 203, +704.33 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 2 markets, would have won 1, -1.25 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 624/672 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4823 · valid comparisons: 4412
- Missing/untrusted: 92 sampling gaps (>6s hole or <20 samples), 281 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.45, typical gap $7.84, worst $359.05
- Coinbase would have named the wrong winner: 106/4412 (2.4%)
- Rounds settling within $10 of the target: 468, wrong winner 100 (21%)
- Rounds settling within $25 of the target: 1163, wrong winner 106 (9%)
- Rounds settling within $50 of the target: 2076, wrong winner 106 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 671 (goal: 300)
- Simulated paper trades: 175 · no-trade (expired/unconfirmed): 496
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 75/175 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -166.78 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 682
- Coinbase trade -> we received it: median 979 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 307/671 | 364 | 0 | +322.99 |
| 10s | 284/671 | 387 | 0 | +294.32 |
| 20s | 241/671 | 430 | 0 | +56.10 |
| 30s | 175/671 | 496 | 0 | -166.78 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 439 · loops: 724240 · loops over 5s: 40 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
