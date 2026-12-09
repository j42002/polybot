# polybot report

Updated 2026-12-09 23:12 UTC | 19338 checkpoints logged | 18627 graded | 3940 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3892 settled rounds observed · 585 alerts (577 delivered) · **151 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 94/3717 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 314
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1584 on 3892 rounds -> model sharper
3. **Simulated profit after fees:** -174.72 on 151 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.04 to +0.72
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 151 trades at the live 0.11 coefficient -187.75 · zero fee -92.33. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 264/577 · 10s 244/577 · 20s 207/577 · 30s 151/577
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 367 runs, stalls over 5s 33/605457 loops, longest BTC price gap 21.8s · checks with no market quote 596/19066 (book fallback used 7350) · bad close samples 77 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 151/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 151/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 350/575 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 151 tickets at every delay (right 63/151): 5s -215.25 · 10s -223.04 · 20s -208.90 · 30s -174.72. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 113, of which right 79/113. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3556 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3519 | 66.2% | 65.5% | +0.007 | -0.008 to +0.022 | $+257.90 | NO EDGE |
| Lean (bet the side BTC is on now) | 3522 | 67.8% | 67.6% | +0.001 | -0.014 to +0.017 | $+50.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1791 | 44.8% | 38.1% | +0.067 | +0.047 to +0.088 | $+1204.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 708 | 63.0% | 50.5% | +0.125 | +0.089 to +0.160 | $+882.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2046 vs market 0.2117 -> **model is sharper**

## 3:30 left (3766 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3718 | 66.4% | 64.4% | +0.020 | +0.006 to +0.034 | $+740.06 | PASSES |
| Lean (bet the side BTC is on now) | 3724 | 72.9% | 71.8% | +0.011 | -0.003 to +0.025 | $+416.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2164 | 37.8% | 32.8% | +0.049 | +0.032 to +0.067 | $+1066.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 416 | 62.7% | 51.3% | +0.115 | +0.070 to +0.160 | $+477.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1830 vs market 0.1873 -> **model is sharper**

## 3:00 left (3789 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3722 | 67.0% | 63.8% | +0.032 | +0.019 to +0.045 | $+1182.92 | PASSES |
| Lean (bet the side BTC is on now) | 3726 | 75.9% | 75.4% | +0.006 | -0.008 to +0.019 | $+208.73 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2406 | 31.7% | 28.1% | +0.036 | +0.021 to +0.052 | $+869.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 150 | 87.3% | 72.4% | +0.149 | +0.095 to +0.203 | $+223.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1649 vs market 0.1671 -> **model is sharper**

## 2:00 left (3786 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3497 | 61.4% | 59.1% | +0.023 | +0.011 to +0.035 | $+796.41 | PASSES |
| Lean (bet the side BTC is on now) | 3429 | 82.2% | 80.2% | +0.020 | +0.008 to +0.032 | $+685.27 | PASSES |
| Edge (model beats the ask by 3c+) | 2843 | 20.6% | 19.1% | +0.015 | +0.003 to +0.027 | $+431.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 95 | 90.5% | 73.1% | +0.175 | +0.115 to +0.234 | $+166.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1265 -> **market is sharper**

## 1:00 left (3730 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2742 | 49.3% | 45.9% | +0.034 | +0.023 to +0.046 | $+942.37 | PASSES |
| Lean (bet the side BTC is on now) | 2244 | 86.6% | 81.3% | +0.053 | +0.039 to +0.066 | $+1179.35 | PASSES |
| Edge (model beats the ask by 3c+) | 3289 | 14.6% | 11.6% | +0.030 | +0.021 to +0.038 | $+972.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3909, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=3908, bias $-4.10, sd $36.44 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4594 | 2317 | 55% | 57% |
| 60%-70% | 4117 | 2493 | 65% | 70% |
| 70%-80% | 3328 | 2228 | 75% | 82% |
| 80%-90% | 6577 | 2938 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3892 | 18447 | 0.1545 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3940 (3892 with decision logging, v16+)
- Markets with a signal: 1242
- Alerts attempted: 585 · delivered: 577 · delivery failed: 8
- Simulated fills (quote available, size not verified): 151
- Expired alerts: 426 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 494 markets, would have won 338, +449.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 231 markets, would have won 183, +618.64 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 534/577 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4031 · valid comparisons: 3717
- Missing/untrusted: 77 sampling gaps (>6s hole or <20 samples), 205 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.36, typical gap $8.13, worst $359.05
- Coinbase would have named the wrong winner: 94/3717 (2.5%)
- Rounds settling within $10 of the target: 380, wrong winner 88 (23%)
- Rounds settling within $25 of the target: 952, wrong winner 94 (10%)
- Rounds settling within $50 of the target: 1694, wrong winner 94 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 576 (goal: 300)
- Simulated paper trades: 151 · no-trade (expired/unconfirmed): 425
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 63/151 = 42% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -174.72 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 585
- Coinbase trade -> we received it: median 979 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1597 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 264/576 | 312 | 0 | +267.01 |
| 10s | 244/576 | 332 | 0 | +205.46 |
| 20s | 207/576 | 369 | 0 | +22.70 |
| 30s | 151/576 | 425 | 0 | -174.72 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 367 · loops: 605457 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
