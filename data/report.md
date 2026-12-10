# polybot report

Updated 2026-12-10 22:55 UTC | 20535 checkpoints logged | 19723 graded | 4183 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4135 settled rounds observed · 628 alerts (620 delivered) · **159 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3950 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 356
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1578 on 4135 rounds -> model sharper
3. **Simulated profit after fees:** -179.62 on 159 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.95 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 159 trades at the live 0.11 coefficient -193.29 · zero fee -93.23. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 276/620 · 10s 255/620 · 20s 218/620 · 30s 159/620
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 392 runs, stalls over 5s 35/646704 loops, longest BTC price gap 21.8s · checks with no market quote 699/20263 (book fallback used 7703) · bad close samples 83 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 159/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 159/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 379/619 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 159 tickets at every delay (right 67/159): 5s -218.67 · 10s -226.46 · 20s -213.79 · 30s -179.62. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 117, of which right 81/117. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3763 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3726 | 66.2% | 65.4% | +0.008 | -0.007 to +0.023 | $+299.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 3729 | 68.0% | 67.6% | +0.004 | -0.011 to +0.019 | $+150.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1894 | 45.0% | 38.2% | +0.068 | +0.048 to +0.088 | $+1288.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 754 | 63.4% | 50.6% | +0.128 | +0.094 to +0.162 | $+964.73 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2110 -> **model is sharper**

## 3:30 left (3982 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3934 | 66.5% | 64.3% | +0.022 | +0.008 to +0.035 | $+858.88 | PASSES |
| Lean (bet the side BTC is on now) | 3940 | 72.9% | 71.7% | +0.012 | -0.002 to +0.025 | $+469.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2285 | 37.9% | 32.9% | +0.050 | +0.033 to +0.067 | $+1145.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 445 | 62.9% | 51.4% | +0.115 | +0.072 to +0.159 | $+513.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1827 vs market 0.1870 -> **model is sharper**

## 3:00 left (4005 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3938 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1320.04 | PASSES |
| Lean (bet the side BTC is on now) | 3942 | 76.2% | 75.4% | +0.008 | -0.004 to +0.021 | $+326.22 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2543 | 32.0% | 28.2% | +0.038 | +0.023 to +0.053 | $+968.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1640 vs market 0.1667 -> **model is sharper**

## 2:00 left (4012 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3709 | 61.6% | 59.4% | +0.022 | +0.011 to +0.034 | $+820.49 | PASSES |
| Lean (bet the side BTC is on now) | 3641 | 82.4% | 80.3% | +0.021 | +0.009 to +0.033 | $+762.88 | PASSES |
| Edge (model beats the ask by 3c+) | 3019 | 20.4% | 19.1% | +0.013 | +0.001 to +0.025 | $+391.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 89.9% | 73.0% | +0.169 | +0.109 to +0.229 | $+167.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1270 vs market 0.1260 -> **market is sharper**

## 1:00 left (3961 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2913 | 49.3% | 45.8% | +0.034 | +0.023 to +0.045 | $+996.76 | PASSES |
| Lean (bet the side BTC is on now) | 2383 | 86.6% | 81.2% | +0.054 | +0.040 to +0.067 | $+1282.69 | PASSES |
| Edge (model beats the ask by 3c+) | 3494 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1008.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0806 vs market 0.0879 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4152, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4151, bias $-3.96, sd $35.86 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4856 | 2463 | 55% | 57% |
| 60%-70% | 4374 | 2647 | 65% | 71% |
| 70%-80% | 3531 | 2370 | 75% | 83% |
| 80%-90% | 6951 | 3115 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4135 | 19543 | 0.154 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4183 (4135 with decision logging, v16+)
- Markets with a signal: 1321
- Alerts attempted: 628 · delivered: 620 · delivery failed: 8
- Simulated fills (quote available, size not verified): 159
- Expired alerts: 461 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 520 markets, would have won 355, +475.35 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 240 markets, would have won 191, +650.78 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 573/620 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4306 · valid comparisons: 3950
- Missing/untrusted: 83 sampling gaps (>6s hole or <20 samples), 241 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.06, typical gap $8.01, worst $359.05
- Coinbase would have named the wrong winner: 96/3950 (2.4%)
- Rounds settling within $10 of the target: 409, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1009, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1795, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 619 (goal: 300)
- Simulated paper trades: 159 · no-trade (expired/unconfirmed): 460
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 67/159 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -179.62 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 628
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 74 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 276/619 | 343 | 0 | +254.10 |
| 10s | 255/619 | 364 | 0 | +202.88 |
| 20s | 218/619 | 401 | 0 | +18.65 |
| 30s | 159/619 | 460 | 0 | -179.62 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 392 · loops: 646704 · loops over 5s: 35 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
