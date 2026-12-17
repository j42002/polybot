# polybot report

Updated 2026-12-17 01:59 UTC | 28478 checkpoints logged | 27161 graded | 5794 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5746 settled rounds observed · 801 alerts (785 delivered) · **206 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5487 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 523
2. **Model vs market accuracy (Brier, lower is better):** model 0.1547 vs market 0.1585 on 5746 rounds -> model sharper
3. **Simulated profit after fees:** -125.94 on 206 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.24 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 206 trades at the live 0.11 coefficient -143.68 · zero fee -13.61. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 388/785 · 10s 353/785 · 20s 300/785 · 30s 206/785
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 547 runs, stalls over 5s 53/902401 loops, longest BTC price gap 21.8s · checks with no market quote 1200/28206 (book fallback used 10744) · bad close samples 114 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 206/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 206/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 482/783 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 206 tickets at every delay (right 91/206): 5s -195.31 · 10s -201.48 · 20s -195.07 · 30s -125.94. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 182, of which right 127/182. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5184 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5144 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+160.58 | NO EDGE |
| Lean (bet the side BTC is on now) | 5147 | 67.9% | 67.9% | -0.000 | -0.013 to +0.012 | $-16.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2539 | 44.3% | 37.8% | +0.065 | +0.048 to +0.082 | $+1652.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 963 | 64.1% | 50.6% | +0.134 | +0.104 to +0.164 | $+1292.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2097 -> **model is sharper**

## 3:30 left (5450 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5397 | 65.9% | 64.5% | +0.014 | +0.002 to +0.025 | $+740.93 | PASSES |
| Lean (bet the side BTC is on now) | 5403 | 72.6% | 72.0% | +0.006 | -0.006 to +0.017 | $+305.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3091 | 36.8% | 32.3% | +0.045 | +0.030 to +0.059 | $+1380.38 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 579 | 63.0% | 51.2% | +0.119 | +0.081 to +0.157 | $+687.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1881 -> **model is sharper**

## 3:00 left (5502 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5422 | 66.0% | 63.5% | +0.025 | +0.014 to +0.036 | $+1372.85 | PASSES |
| Lean (bet the side BTC is on now) | 5429 | 75.9% | 75.3% | +0.005 | -0.006 to +0.016 | $+275.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3453 | 31.8% | 27.8% | +0.040 | +0.027 to +0.053 | $+1376.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 84.3% | 72.1% | +0.122 | +0.071 to +0.173 | $+241.50 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1687 -> **model is sharper**

## 2:00 left (5538 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5164 | 61.9% | 59.8% | +0.022 | +0.012 to +0.031 | $+1120.99 | PASSES |
| Lean (bet the side BTC is on now) | 5080 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1134.82 | PASSES |
| Edge (model beats the ask by 3c+) | 4140 | 21.2% | 19.4% | +0.019 | +0.009 to +0.029 | $+773.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 146 | 92.5% | 73.0% | +0.195 | +0.151 to +0.239 | $+284.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1277 vs market 0.1277 -> **model is sharper**

## 1:00 left (5487 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4080 | 49.4% | 46.6% | +0.028 | +0.019 to +0.038 | $+1147.18 | PASSES |
| Lean (bet the side BTC is on now) | 3383 | 86.9% | 81.9% | +0.050 | +0.039 to +0.061 | $+1690.06 | PASSES |
| Edge (model beats the ask by 3c+) | 4836 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1461.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0809 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5760, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5759, bias $-2.77, sd $32.42 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6640 | 3383 | 55% | 57% |
| 60%-70% | 6147 | 3690 | 65% | 70% |
| 70%-80% | 4870 | 3286 | 75% | 83% |
| 80%-90% | 9493 | 4328 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5746 | 26981 | 0.1547 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5794 (5746 with decision logging, v16+)
- Markets with a signal: 1722
- Alerts attempted: 801 · delivered: 785 · delivery failed: 16
- Simulated fills (quote available, size not verified): 206
- Expired alerts: 579 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 708 markets, would have won 487, +697.75 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 298 markets, would have won 241, +831.75 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 734/785 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6010 · valid comparisons: 5487
- Missing/untrusted: 114 sampling gaps (>6s hole or <20 samples), 371 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.32, worst $359.05
- Coinbase would have named the wrong winner: 124/5487 (2.3%)
- Rounds settling within $10 of the target: 614, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1505, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2668, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 783 (goal: 300)
- Simulated paper trades: 206 · no-trade (expired/unconfirmed): 577
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 91/206 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -125.94 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 801
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 388/783 | 395 | 0 | +603.34 |
| 10s | 353/783 | 430 | 0 | +522.08 |
| 20s | 300/783 | 483 | 0 | +236.18 |
| 30s | 206/783 | 577 | 0 | -125.94 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 547 · loops: 902401 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
