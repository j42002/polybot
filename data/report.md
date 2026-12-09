# polybot report

Updated 2026-12-09 18:28 UTC | 19076 checkpoints logged | 18375 graded | 3887 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3839 settled rounds observed · 576 alerts (568 delivered) · **149 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 93/3667 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 309
2. **Model vs market accuracy (Brier, lower is better):** model 0.1543 vs market 0.1583 on 3839 rounds -> model sharper
3. **Simulated profit after fees:** -175.24 on 149 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.07 to +0.72
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 149 trades at the live 0.11 coefficient -188.08 · zero fee -94.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 260/568 · 10s 241/568 · 20s 204/568 · 30s 149/568
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 362 runs, stalls over 5s 33/597208 loops, longest BTC price gap 21.8s · checks with no market quote 590/18804 (book fallback used 7228) · bad close samples 76 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 149/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 149/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 345/567 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 149 tickets at every delay (right 62/149): 5s -211.19 · 10s -218.98 · 20s -204.84 · 30s -175.24. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 111, of which right 77/111. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3506 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3469 | 66.4% | 65.5% | +0.009 | -0.006 to +0.024 | $+307.23 | NO EDGE |
| Lean (bet the side BTC is on now) | 3472 | 67.9% | 67.6% | +0.002 | -0.013 to +0.018 | $+77.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1766 | 45.1% | 38.2% | +0.069 | +0.048 to +0.090 | $+1217.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 702 | 63.1% | 50.6% | +0.125 | +0.090 to +0.161 | $+880.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2116 -> **model is sharper**

## 3:30 left (3715 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3667 | 66.5% | 64.5% | +0.021 | +0.007 to +0.035 | $+760.83 | PASSES |
| Lean (bet the side BTC is on now) | 3673 | 73.0% | 71.8% | +0.012 | -0.002 to +0.026 | $+452.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2136 | 37.7% | 32.9% | +0.048 | +0.030 to +0.066 | $+1028.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 412 | 62.6% | 51.3% | +0.113 | +0.067 to +0.158 | $+464.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1868 -> **model is sharper**

## 3:00 left (3739 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3673 | 67.0% | 63.9% | +0.031 | +0.018 to +0.044 | $+1131.40 | PASSES |
| Lean (bet the side BTC is on now) | 3677 | 75.9% | 75.4% | +0.006 | -0.008 to +0.019 | $+203.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2373 | 31.7% | 28.1% | +0.036 | +0.020 to +0.052 | $+853.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 148 | 87.8% | 72.4% | +0.155 | +0.101 to +0.208 | $+228.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1669 -> **model is sharper**

## 2:00 left (3735 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3449 | 61.1% | 59.0% | +0.022 | +0.010 to +0.033 | $+742.44 | PASSES |
| Lean (bet the side BTC is on now) | 3381 | 82.3% | 80.3% | +0.020 | +0.008 to +0.032 | $+673.22 | PASSES |
| Edge (model beats the ask by 3c+) | 2810 | 20.7% | 19.2% | +0.015 | +0.003 to +0.027 | $+432.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 94 | 90.4% | 73.1% | +0.174 | +0.113 to +0.234 | $+163.22 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1267 -> **market is sharper**

## 1:00 left (3680 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2705 | 49.3% | 45.9% | +0.034 | +0.023 to +0.046 | $+930.18 | PASSES |
| Lean (bet the side BTC is on now) | 2214 | 86.5% | 81.4% | +0.051 | +0.037 to +0.065 | $+1136.61 | PASSES |
| Edge (model beats the ask by 3c+) | 3248 | 14.7% | 11.7% | +0.030 | +0.021 to +0.039 | $+976.14 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3856, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3855, bias $-4.15, sd $36.50 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4520 | 2281 | 55% | 57% |
| 60%-70% | 4065 | 2456 | 65% | 70% |
| 70%-80% | 3277 | 2197 | 75% | 82% |
| 80%-90% | 6502 | 2903 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3839 | 18195 | 0.1543 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3887 (3839 with decision logging, v16+)
- Markets with a signal: 1230
- Alerts attempted: 576 · delivered: 568 · delivery failed: 8
- Simulated fills (quote available, size not verified): 149
- Expired alerts: 419 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 491 markets, would have won 335, +439.95 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 229 markets, would have won 183, +630.09 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 526/568 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3976 · valid comparisons: 3667
- Missing/untrusted: 76 sampling gaps (>6s hole or <20 samples), 201 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.45, typical gap $8.14, worst $359.05
- Coinbase would have named the wrong winner: 93/3667 (2.5%)
- Rounds settling within $10 of the target: 375, wrong winner 87 (23%)
- Rounds settling within $25 of the target: 944, wrong winner 93 (10%)
- Rounds settling within $50 of the target: 1678, wrong winner 93 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 567 (goal: 300)
- Simulated paper trades: 149 · no-trade (expired/unconfirmed): 418
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/149 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -175.24 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 576
- Coinbase trade -> we received it: median 988 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1592 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 260/567 | 307 | 0 | +239.86 |
| 10s | 241/567 | 326 | 0 | +196.26 |
| 20s | 204/567 | 363 | 0 | +13.50 |
| 30s | 149/567 | 418 | 0 | -175.24 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 362 · loops: 597208 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
