# polybot report

Updated 2026-12-15 16:45 UTC | 26751 checkpoints logged | 25439 graded | 5439 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5391 settled rounds observed · 762 alerts (747 delivered) · **195 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5152 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 474
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1580 on 5391 rounds -> model sharper
3. **Simulated profit after fees:** -135.65 on 195 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.35 to +0.96
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 195 trades at the live 0.11 coefficient -152.40 · zero fee -29.68. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 363/747 · 10s 332/747 · 20s 283/747 · 30s 195/747
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 512 runs, stalls over 5s 50/844660 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26479 (book fallback used 9993) · bad close samples 108 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 195/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 195/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 458/746 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 195 tickets at every delay (right 86/195): 5s -191.83 · 10s -198.02 · 20s -191.61 · 30s -135.65. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 168, of which right 117/168. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4836 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4796 | 66.3% | 65.6% | +0.007 | -0.006 to +0.020 | $+342.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 4799 | 68.0% | 67.8% | +0.001 | -0.012 to +0.014 | $+49.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2378 | 44.5% | 38.0% | +0.065 | +0.047 to +0.083 | $+1537.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 912 | 63.6% | 50.7% | +0.129 | +0.098 to +0.160 | $+1175.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2094 -> **model is sharper**

## 3:30 left (5101 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5049 | 66.4% | 64.5% | +0.018 | +0.006 to +0.030 | $+924.07 | PASSES |
| Lean (bet the side BTC is on now) | 5055 | 72.7% | 71.9% | +0.008 | -0.004 to +0.019 | $+380.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2895 | 37.1% | 32.6% | +0.045 | +0.030 to +0.061 | $+1314.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 556 | 62.8% | 51.4% | +0.114 | +0.075 to +0.153 | $+633.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1836 vs market 0.1873 -> **model is sharper**

## 3:00 left (5154 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5077 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1420.28 | PASSES |
| Lean (bet the side BTC is on now) | 5084 | 75.9% | 75.3% | +0.006 | -0.006 to +0.017 | $+288.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3249 | 32.2% | 28.0% | +0.042 | +0.028 to +0.055 | $+1354.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1684 -> **model is sharper**

## 2:00 left (5196 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4842 | 61.7% | 59.6% | +0.021 | +0.011 to +0.031 | $+1019.96 | PASSES |
| Lean (bet the side BTC is on now) | 4762 | 82.5% | 80.3% | +0.023 | +0.012 to +0.033 | $+1071.52 | PASSES |
| Edge (model beats the ask by 3c+) | 3879 | 21.0% | 19.4% | +0.016 | +0.006 to +0.027 | $+639.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 135 | 91.9% | 73.1% | +0.187 | +0.140 to +0.234 | $+252.99 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1271 -> **market is sharper**

## 1:00 left (5152 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3826 | 49.5% | 46.4% | +0.030 | +0.020 to +0.040 | $+1150.97 | PASSES |
| Lean (bet the side BTC is on now) | 3165 | 86.8% | 81.8% | +0.050 | +0.039 to +0.062 | $+1591.72 | PASSES |
| Edge (model beats the ask by 3c+) | 4539 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1342.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0814 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5405, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5404, bias $-2.86, sd $32.79 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6225 | 3171 | 55% | 57% |
| 60%-70% | 5725 | 3443 | 65% | 70% |
| 70%-80% | 4552 | 3069 | 75% | 83% |
| 80%-90% | 8926 | 4060 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5391 | 25259 | 0.1544 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5439 (5391 with decision logging, v16+)
- Markets with a signal: 1631
- Alerts attempted: 762 · delivered: 747 · delivery failed: 15
- Simulated fills (quote available, size not verified): 195
- Expired alerts: 552 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 663 markets, would have won 450, +586.31 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 285 markets, would have won 229, +784.18 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 696/747 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5626 · valid comparisons: 5152
- Missing/untrusted: 108 sampling gaps (>6s hole or <20 samples), 328 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.82, typical gap $7.50, worst $359.05
- Coinbase would have named the wrong winner: 120/5152 (2.3%)
- Rounds settling within $10 of the target: 579, wrong winner 114 (20%)
- Rounds settling within $25 of the target: 1421, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2522, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 746 (goal: 300)
- Simulated paper trades: 195 · no-trade (expired/unconfirmed): 551
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 86/195 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -135.65 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 762
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 363/746 | 383 | 0 | +534.23 |
| 10s | 332/746 | 414 | 0 | +480.09 |
| 20s | 283/746 | 463 | 0 | +213.71 |
| 30s | 195/746 | 551 | 0 | -135.65 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 512 · loops: 844660 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
