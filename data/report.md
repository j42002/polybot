# polybot report

Updated 2026-12-11 22:38 UTC | 21837 checkpoints logged | 20717 graded | 4437 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4389 settled rounds observed · 655 alerts (645 delivered) · **164 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4196 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 385
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1579 on 4389 rounds -> model sharper
3. **Simulated profit after fees:** -156.55 on 164 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.76 to +0.85
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 164 trades at the live 0.11 coefficient -170.68 · zero fee -67.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 287/645 · 10s 266/645 · 20s 227/645 · 30s 164/645
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 417 runs, stalls over 5s 39/687942 loops, longest BTC price gap 21.8s · checks with no market quote 1009/21565 (book fallback used 8052) · bad close samples 89 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 164/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 164/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 394/644 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 164 tickets at every delay (right 70/164): 5s -192.09 · 10s -199.88 · 20s -190.55 · 30s -156.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3912 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3872 | 65.9% | 65.4% | +0.005 | -0.010 to +0.019 | $+185.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 3875 | 67.9% | 67.7% | +0.002 | -0.012 to +0.017 | $+80.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1966 | 45.1% | 38.1% | +0.070 | +0.050 to +0.089 | $+1370.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 775 | 63.4% | 50.6% | +0.128 | +0.095 to +0.161 | $+992.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2045 vs market 0.2113 -> **model is sharper**

## 3:30 left (4154 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4102 | 66.4% | 64.3% | +0.021 | +0.008 to +0.034 | $+859.26 | PASSES |
| Lean (bet the side BTC is on now) | 4108 | 72.8% | 71.7% | +0.010 | -0.003 to +0.024 | $+426.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2384 | 38.1% | 32.9% | +0.053 | +0.036 to +0.069 | $+1252.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 470 | 63.2% | 51.4% | +0.118 | +0.076 to +0.160 | $+553.18 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1832 vs market 0.1879 -> **model is sharper**

## 3:00 left (4203 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4130 | 66.9% | 63.5% | +0.034 | +0.021 to +0.046 | $+1384.09 | PASSES |
| Lean (bet the side BTC is on now) | 4134 | 76.0% | 75.3% | +0.007 | -0.005 to +0.020 | $+298.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2654 | 32.2% | 28.1% | +0.041 | +0.026 to +0.056 | $+1078.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 158 | 86.7% | 72.4% | +0.143 | +0.089 to +0.197 | $+226.49 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1677 -> **model is sharper**

## 2:00 left (4244 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3925 | 61.8% | 59.5% | +0.023 | +0.012 to +0.035 | $+921.84 | PASSES |
| Lean (bet the side BTC is on now) | 3854 | 82.6% | 80.3% | +0.024 | +0.012 to +0.035 | $+906.33 | PASSES |
| Edge (model beats the ask by 3c+) | 3185 | 20.8% | 19.2% | +0.016 | +0.005 to +0.028 | $+519.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 104 | 90.4% | 73.0% | +0.174 | +0.117 to +0.232 | $+181.25 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1266 vs market 0.1263 -> **market is sharper**

## 1:00 left (4204 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3095 | 49.3% | 45.9% | +0.034 | +0.023 to +0.045 | $+1053.82 | PASSES |
| Lean (bet the side BTC is on now) | 2535 | 87.0% | 81.4% | +0.056 | +0.043 to +0.068 | $+1407.80 | PASSES |
| Edge (model beats the ask by 3c+) | 3709 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1065.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0795 vs market 0.0872 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4403, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4402, bias $-3.77, sd $35.23 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5075 | 2582 | 55% | 57% |
| 60%-70% | 4580 | 2775 | 65% | 71% |
| 70%-80% | 3704 | 2492 | 75% | 83% |
| 80%-90% | 7347 | 3322 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4389 | 20537 | 0.1538 | 0.1579 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4437 (4389 with decision logging, v16+)
- Markets with a signal: 1372
- Alerts attempted: 655 · delivered: 645 · delivery failed: 10
- Simulated fills (quote available, size not verified): 164
- Expired alerts: 481 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 541 markets, would have won 370, +504.89 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 247 markets, would have won 198, +686.40 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 598/645 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4581 · valid comparisons: 4196
- Missing/untrusted: 89 sampling gaps (>6s hole or <20 samples), 258 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.73, typical gap $7.91, worst $359.05
- Coinbase would have named the wrong winner: 97/4196 (2.3%)
- Rounds settling within $10 of the target: 428, wrong winner 91 (21%)
- Rounds settling within $25 of the target: 1070, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1922, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 644 (goal: 300)
- Simulated paper trades: 164 · no-trade (expired/unconfirmed): 480
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 70/164 = 43% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -156.55 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 655
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 287/644 | 357 | 0 | +310.62 |
| 10s | 266/644 | 378 | 0 | +259.40 |
| 20s | 227/644 | 417 | 0 | +76.29 |
| 30s | 164/644 | 480 | 0 | -156.55 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 417 · loops: 687942 · loops over 5s: 39 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
