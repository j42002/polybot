# polybot report

Updated 2026-12-09 03:17 UTC | 18240 checkpoints logged | 17566 graded | 3716 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3668 settled rounds observed · 542 alerts (535 delivered) · **144 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 91/3504 valid rounds (2.6%) where Coinbase points at the wrong winner · missing 296
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1578 on 3668 rounds -> model sharper
3. **Simulated profit after fees:** -195.91 on 144 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.27 to +0.55
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 144 trades at the live 0.11 coefficient -208.29 · zero fee -117.65. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 251/535 · 10s 234/535 · 20s 198/535 · 30s 144/535
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 346 runs, stalls over 5s 32/570812 loops, longest BTC price gap 21.8s · checks with no market quote 560/17968 (book fallback used 6880) · bad close samples 73 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 144/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 144/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 321/534 delivered alerts (60%) vs average break-even 50% at the alert price.
- Same 144 tickets at every delay (right 59/144): 5s -229.02 · 10s -234.03 · 20s -219.97 · 30s -195.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 107, of which right 75/107. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3350 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3313 | 66.8% | 65.6% | +0.012 | -0.003 to +0.028 | $+401.08 | NO EDGE |
| Lean (bet the side BTC is on now) | 3316 | 68.1% | 67.7% | +0.003 | -0.012 to +0.019 | $+114.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1689 | 44.9% | 38.1% | +0.068 | +0.046 to +0.089 | $+1143.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 670 | 63.0% | 50.5% | +0.125 | +0.089 to +0.161 | $+836.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2108 -> **model is sharper**

## 3:30 left (3552 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3504 | 66.6% | 64.6% | +0.020 | +0.006 to +0.034 | $+690.99 | PASSES |
| Lean (bet the side BTC is on now) | 3510 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+382.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2042 | 37.1% | 32.8% | +0.043 | +0.025 to +0.061 | $+878.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 388 | 62.1% | 51.5% | +0.106 | +0.059 to +0.153 | $+412.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1823 vs market 0.1858 -> **model is sharper**

## 3:00 left (3576 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3511 | 67.0% | 64.1% | +0.029 | +0.016 to +0.042 | $+1018.18 | PASSES |
| Lean (bet the side BTC is on now) | 3515 | 75.9% | 75.5% | +0.004 | -0.009 to +0.018 | $+156.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2266 | 31.3% | 27.9% | +0.034 | +0.018 to +0.050 | $+762.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 139 | 87.1% | 72.1% | +0.149 | +0.092 to +0.206 | $+207.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1665 -> **model is sharper**

## 2:00 left (3570 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3290 | 60.8% | 59.0% | +0.018 | +0.005 to +0.030 | $+580.25 | PASSES |
| Lean (bet the side BTC is on now) | 3225 | 82.1% | 80.2% | +0.019 | +0.006 to +0.031 | $+608.83 | PASSES |
| Edge (model beats the ask by 3c+) | 2694 | 20.7% | 19.2% | +0.015 | +0.003 to +0.027 | $+398.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 91 | 90.1% | 72.9% | +0.172 | +0.109 to +0.234 | $+156.16 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1278 vs market 0.1271 -> **market is sharper**

## 1:00 left (3518 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2581 | 49.4% | 46.0% | +0.034 | +0.023 to +0.046 | $+885.96 | PASSES |
| Lean (bet the side BTC is on now) | 2108 | 86.5% | 81.4% | +0.051 | +0.037 to +0.065 | $+1076.56 | PASSES |
| Edge (model beats the ask by 3c+) | 3097 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+929.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3685, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3684, bias $-4.36, sd $36.87 (set BASIS_SD near 37)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4317 | 2175 | 55% | 57% |
| 60%-70% | 3856 | 2333 | 65% | 71% |
| 70%-80% | 3136 | 2099 | 75% | 82% |
| 80%-90% | 6246 | 2778 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3668 | 17386 | 0.1542 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3716 (3668 with decision logging, v16+)
- Markets with a signal: 1168
- Alerts attempted: 542 · delivered: 535 · delivery failed: 7
- Simulated fills (quote available, size not verified): 144
- Expired alerts: 391 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 467 markets, would have won 317, +410.47 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 220 markets, would have won 176, +604.08 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 494/535 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3800 · valid comparisons: 3504
- Missing/untrusted: 73 sampling gaps (>6s hole or <20 samples), 191 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.67, typical gap $8.20, worst $359.05
- Coinbase would have named the wrong winner: 91/3504 (2.6%)
- Rounds settling within $10 of the target: 361, wrong winner 85 (24%)
- Rounds settling within $25 of the target: 906, wrong winner 91 (10%)
- Rounds settling within $50 of the target: 1604, wrong winner 91 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 534 (goal: 300)
- Simulated paper trades: 144 · no-trade (expired/unconfirmed): 390
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 59/144 = 41% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -195.91 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 542
- Coinbase trade -> we received it: median 992 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1582 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 251/534 | 283 | 0 | +224.03 |
| 10s | 234/534 | 300 | 0 | +176.71 |
| 20s | 198/534 | 336 | 0 | +8.93 |
| 30s | 144/534 | 390 | 0 | -195.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 346 · loops: 570812 · loops over 5s: 32 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
