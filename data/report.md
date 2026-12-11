# polybot report

Updated 2026-12-11 13:08 UTC | 21316 checkpoints logged | 20305 graded | 4334 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4286 settled rounds observed · 644 alerts (635 delivered) · **162 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4096 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 375
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 4286 rounds -> model sharper
3. **Simulated profit after fees:** -164.66 on 162 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.82 to +0.79
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 162 trades at the live 0.11 coefficient -178.59 · zero fee -76.62. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 283/635 · 10s 262/635 · 20s 224/635 · 30s 162/635
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 407 runs, stalls over 5s 37/671448 loops, longest BTC price gap 21.8s · checks with no market quote 899/21044 (book fallback used 7890) · bad close samples 86 · undelivered alerts 9 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 162/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 162/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 389/634 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 162 tickets at every delay (right 69/162): 5s -200.27 · 10s -208.06 · 20s -198.73 · 30s -164.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 121, of which right 85/121. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3849 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3809 | 66.0% | 65.4% | +0.005 | -0.009 to +0.020 | $+205.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 3812 | 68.0% | 67.7% | +0.003 | -0.011 to +0.018 | $+132.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1938 | 45.1% | 38.1% | +0.070 | +0.050 to +0.090 | $+1353.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 766 | 63.4% | 50.6% | +0.129 | +0.095 to +0.162 | $+986.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2109 -> **model is sharper**

## 3:30 left (4079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4027 | 66.5% | 64.3% | +0.021 | +0.008 to +0.035 | $+864.53 | PASSES |
| Lean (bet the side BTC is on now) | 4033 | 72.9% | 71.8% | +0.011 | -0.002 to +0.025 | $+459.06 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2343 | 38.0% | 32.9% | +0.051 | +0.034 to +0.068 | $+1201.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 458 | 63.3% | 51.4% | +0.119 | +0.076 to +0.161 | $+543.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1871 -> **model is sharper**

## 3:00 left (4121 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4048 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1358.76 | PASSES |
| Lean (bet the side BTC is on now) | 4052 | 76.1% | 75.3% | +0.008 | -0.005 to +0.021 | $+326.19 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2606 | 32.0% | 28.1% | +0.039 | +0.024 to +0.054 | $+1016.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 156 | 87.2% | 72.3% | +0.149 | +0.095 to +0.202 | $+231.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1641 vs market 0.1669 -> **model is sharper**

## 2:00 left (4150 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3835 | 61.7% | 59.5% | +0.023 | +0.011 to +0.034 | $+871.04 | PASSES |
| Lean (bet the side BTC is on now) | 3764 | 82.6% | 80.3% | +0.023 | +0.012 to +0.035 | $+868.61 | PASSES |
| Edge (model beats the ask by 3c+) | 3112 | 20.5% | 19.1% | +0.014 | +0.003 to +0.025 | $+435.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 101 | 90.1% | 73.0% | +0.171 | +0.112 to +0.230 | $+172.55 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1263 vs market 0.1255 -> **market is sharper**

## 1:00 left (4106 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3021 | 49.0% | 45.7% | +0.033 | +0.022 to +0.044 | $+990.47 | PASSES |
| Lean (bet the side BTC is on now) | 2470 | 86.8% | 81.3% | +0.055 | +0.042 to +0.068 | $+1359.61 | PASSES |
| Edge (model beats the ask by 3c+) | 3622 | 14.5% | 11.7% | +0.028 | +0.020 to +0.036 | $+1016.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0802 vs market 0.0875 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4300, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4299, bias $-3.84, sd $35.43 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4984 | 2530 | 55% | 57% |
| 60%-70% | 4491 | 2724 | 65% | 71% |
| 70%-80% | 3629 | 2438 | 75% | 83% |
| 80%-90% | 7190 | 3234 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4286 | 20125 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4334 (4286 with decision logging, v16+)
- Markets with a signal: 1350
- Alerts attempted: 644 · delivered: 635 · delivery failed: 9
- Simulated fills (quote available, size not verified): 162
- Expired alerts: 473 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 529 markets, would have won 362, +492.43 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 244 markets, would have won 195, +669.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 588/635 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4471 · valid comparisons: 4096
- Missing/untrusted: 86 sampling gaps (>6s hole or <20 samples), 251 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.84, typical gap $7.96, worst $359.05
- Coinbase would have named the wrong winner: 97/4096 (2.4%)
- Rounds settling within $10 of the target: 419, wrong winner 91 (22%)
- Rounds settling within $25 of the target: 1048, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1874, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 634 (goal: 300)
- Simulated paper trades: 162 · no-trade (expired/unconfirmed): 472
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 69/162 = 43% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -164.66 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 644
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 283/634 | 351 | 0 | +305.78 |
| 10s | 262/634 | 372 | 0 | +254.56 |
| 20s | 224/634 | 410 | 0 | +60.97 |
| 30s | 162/634 | 472 | 0 | -164.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 407 · loops: 671448 · loops over 5s: 37 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
