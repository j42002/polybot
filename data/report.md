# polybot report

Updated 2026-12-29 01:49 UTC | 43815 checkpoints logged | 39021 graded | 8897 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8849 settled rounds observed · 1160 alerts (1130 delivered) · **289 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 174/8450 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 877
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1572 on 8849 rounds -> model sharper
3. **Simulated profit after fees:** -318.92 on 289 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 289 trades at the live 0.11 coefficient -343.55 · zero fee -163.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 577/1130 · 10s 504/1130 · 20s 395/1130 · 30s 290/1130
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 849 runs, stalls over 5s 89/1400596 loops, longest BTC price gap 1162.7s · checks with no market quote 4681/43543 (book fallback used 14271) · bad close samples 188 · undelivered alerts 30 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 289/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 289/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 691/1128 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 289 tickets at every delay (right 120/289): 5s -417.29 · 10s -423.91 · 20s -406.58 · 30s -318.92. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 287, of which right 196/287. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6979 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6931 | 66.0% | 65.3% | +0.006 | -0.004 to +0.017 | $+434.19 | NO EDGE |
| Lean (bet the side BTC is on now) | 6942 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+231.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3415 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2210.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1357 | 64.0% | 50.8% | +0.132 | +0.107 to +0.157 | $+1788.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7451 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7388 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1188.99 | PASSES |
| Lean (bet the side BTC is on now) | 7403 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+573.66 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4190 | 38.3% | 33.3% | +0.049 | +0.037 to +0.062 | $+2068.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 842 | 62.7% | 50.9% | +0.118 | +0.086 to +0.150 | $+995.88 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7665 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7568 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1972.60 | PASSES |
| Lean (bet the side BTC is on now) | 7584 | 75.7% | 75.0% | +0.008 | -0.002 to +0.017 | $+571.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4717 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1790.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 274 | 85.8% | 72.2% | +0.136 | +0.095 to +0.177 | $+372.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1685 -> **model is sharper**

## 2:00 left (8466 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7949 | 61.8% | 59.4% | +0.024 | +0.016 to +0.032 | $+1878.68 | PASSES |
| Lean (bet the side BTC is on now) | 7839 | 81.7% | 79.7% | +0.020 | +0.012 to +0.029 | $+1605.58 | PASSES |
| Edge (model beats the ask by 3c+) | 6295 | 22.4% | 20.1% | +0.024 | +0.015 to +0.032 | $+1481.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 250 | 90.0% | 72.1% | +0.179 | +0.141 to +0.216 | $+446.42 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1311 -> **model is sharper**

## 1:00 left (8460 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6412 | 50.5% | 47.3% | +0.032 | +0.024 to +0.039 | $+2046.79 | PASSES |
| Lean (bet the side BTC is on now) | 5378 | 86.7% | 81.6% | +0.051 | +0.042 to +0.060 | $+2751.99 | PASSES |
| Edge (model beats the ask by 3c+) | 7453 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1995.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0837 vs market 0.0895 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8863, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8861, bias $-1.35, sd $32.05 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9511 | 4897 | 55% | 57% |
| 60%-70% | 8644 | 5311 | 65% | 71% |
| 70%-80% | 6915 | 4766 | 75% | 83% |
| 80%-90% | 13940 | 6520 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8849 | 38841 | 0.1536 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8897 (8849 with decision logging, v16+)
- Markets with a signal: 2493
- Alerts attempted: 1160 · delivered: 1130 · delivery failed: 30
- Simulated fills (quote available, size not verified): 290
- Expired alerts: 840 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 999 markets, would have won 692, +973.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 440 markets, would have won 353, +1188.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 57 markets, would have won 47, +105.27 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1075/1130 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9327 · valid comparisons: 8450
- Missing/untrusted: 188 sampling gaps (>6s hole or <20 samples), 651 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.75, worst $559.71
- Coinbase would have named the wrong winner: 174/8450 (2.1%)
- Rounds settling within $10 of the target: 1078, wrong winner 163 (15%)
- Rounds settling within $25 of the target: 2603, wrong winner 170 (7%)
- Rounds settling within $50 of the target: 4494, wrong winner 170 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1128 (goal: 300)
- Simulated paper trades: 289 · no-trade (expired/unconfirmed): 839
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 120/289 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -318.92 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1160
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 576/1128 | 552 | 0 | +693.24 |
| 10s | 503/1128 | 625 | 0 | +499.88 |
| 20s | 394/1128 | 734 | 0 | +21.81 |
| 30s | 289/1128 | 839 | 0 | -318.92 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 849 · loops: 1400596 · loops over 5s: 89 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
