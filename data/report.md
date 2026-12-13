# polybot report

Updated 2026-12-13 15:25 UTC | 24034 checkpoints logged | 22783 graded | 4882 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4834 settled rounds observed · 712 alerts (698 delivered) · **185 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 113/4624 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 430
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1587 on 4834 rounds -> model sharper
3. **Simulated profit after fees:** -96.22 on 185 trades of $10 · win rate 45% vs break-even 45%, 95% range per trade -2.22 to +1.18
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 185 trades at the live 0.11 coefficient -112.05 · zero fee +3.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 327/698 · 10s 303/698 · 20s 258/698 · 30s 185/698
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 460 runs, stalls over 5s 45/758872 loops, longest BTC price gap 21.8s · checks with no market quote 1137/23762 (book fallback used 8855) · bad close samples 96 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 185/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 185/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 427/697 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 185 tickets at every delay (right 83/185): 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 142, of which right 95/142. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4308 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4268 | 65.7% | 65.4% | +0.002 | -0.012 to +0.016 | $+88.93 | NO EDGE |
| Lean (bet the side BTC is on now) | 4271 | 67.6% | 67.6% | -0.000 | -0.014 to +0.014 | $-9.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2146 | 45.2% | 38.2% | +0.070 | +0.051 to +0.089 | $+1504.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 841 | 63.5% | 50.5% | +0.129 | +0.098 to +0.161 | $+1088.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2048 vs market 0.2116 -> **model is sharper**

## 3:30 left (4566 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4514 | 66.2% | 64.4% | +0.019 | +0.006 to +0.031 | $+842.30 | PASSES |
| Lean (bet the side BTC is on now) | 4520 | 72.4% | 71.7% | +0.007 | -0.006 to +0.019 | $+300.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2605 | 38.3% | 33.1% | +0.052 | +0.036 to +0.068 | $+1354.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 508 | 63.0% | 51.6% | +0.114 | +0.073 to +0.154 | $+577.25 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1886 -> **model is sharper**

## 3:00 left (4618 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4542 | 66.4% | 63.5% | +0.029 | +0.017 to +0.041 | $+1310.61 | PASSES |
| Lean (bet the side BTC is on now) | 4548 | 75.5% | 75.1% | +0.004 | -0.008 to +0.016 | $+179.89 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2917 | 32.6% | 28.3% | +0.043 | +0.029 to +0.058 | $+1264.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 174 | 85.1% | 72.0% | +0.131 | +0.077 to +0.184 | $+227.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1693 -> **model is sharper**

## 2:00 left (4666 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4336 | 61.7% | 59.4% | +0.023 | +0.012 to +0.034 | $+999.71 | PASSES |
| Lean (bet the side BTC is on now) | 4260 | 82.6% | 80.1% | +0.024 | +0.014 to +0.035 | $+1043.27 | PASSES |
| Edge (model beats the ask by 3c+) | 3487 | 21.3% | 19.6% | +0.017 | +0.006 to +0.028 | $+588.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 123 | 91.9% | 73.1% | +0.188 | +0.139 to +0.237 | $+231.36 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1271 -> **market is sharper**

## 1:00 left (4625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3433 | 49.5% | 46.5% | +0.031 | +0.020 to +0.041 | $+1047.36 | PASSES |
| Lean (bet the side BTC is on now) | 2835 | 86.9% | 81.5% | +0.054 | +0.042 to +0.066 | $+1530.84 | PASSES |
| Edge (model beats the ask by 3c+) | 4070 | 14.6% | 11.8% | +0.028 | +0.020 to +0.036 | $+1134.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4848, bias $-0.01, sd $0.24 (set BASIS_SD near 0)
- spot at open: n=4847, bias $-3.16, sd $33.88 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5609 | 2859 | 55% | 57% |
| 60%-70% | 5087 | 3078 | 65% | 70% |
| 70%-80% | 4078 | 2746 | 75% | 83% |
| 80%-90% | 7998 | 3645 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4834 | 22603 | 0.1547 | 0.1587 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4882 (4834 with decision logging, v16+)
- Markets with a signal: 1494
- Alerts attempted: 712 · delivered: 698 · delivery failed: 14
- Simulated fills (quote available, size not verified): 185
- Expired alerts: 513 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 592 markets, would have won 404, +535.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 267 markets, would have won 215, +743.61 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 28 markets, would have won 20, +27.53 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 649/698 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5054 · valid comparisons: 4624
- Missing/untrusted: 96 sampling gaps (>6s hole or <20 samples), 296 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.16, typical gap $7.78, worst $359.05
- Coinbase would have named the wrong winner: 113/4624 (2.4%)
- Rounds settling within $10 of the target: 514, wrong winner 107 (21%)
- Rounds settling within $25 of the target: 1274, wrong winner 113 (9%)
- Rounds settling within $50 of the target: 2249, wrong winner 113 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 697 (goal: 300)
- Simulated paper trades: 185 · no-trade (expired/unconfirmed): 512
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 83/185 = 45% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -96.22 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 712
- Coinbase trade -> we received it: median 987 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 72 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 327/697 | 370 | 0 | +376.81 |
| 10s | 303/697 | 394 | 0 | +358.54 |
| 20s | 258/697 | 439 | 0 | +139.31 |
| 30s | 185/697 | 512 | 0 | -96.22 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 460 · loops: 758872 · loops over 5s: 45 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
