# polybot report

Updated 2026-12-16 02:15 UTC | 27172 checkpoints logged | 25861 graded | 5526 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5478 settled rounds observed · 774 alerts (758 delivered) · **198 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 120/5234 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 502
2. **Model vs market accuracy (Brier, lower is better):** model 0.1545 vs market 0.1583 on 5478 rounds -> model sharper
3. **Simulated profit after fees:** -130.55 on 198 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.29 to +0.97
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 198 trades at the live 0.11 coefficient -147.52 · zero fee -23.14. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 371/758 · 10s 339/758 · 20s 289/758 · 30s 198/758
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 522 runs, stalls over 5s 53/861151 loops, longest BTC price gap 21.8s · checks with no market quote 1198/26900 (book fallback used 10177) · bad close samples 110 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 198/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 198/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 467/757 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 198 tickets at every delay (right 88/198): 5s -186.73 · 10s -192.92 · 20s -186.51 · 30s -130.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 173, of which right 121/173. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4922 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4882 | 66.1% | 65.6% | +0.005 | -0.008 to +0.017 | $+222.96 | NO EDGE |
| Lean (bet the side BTC is on now) | 4885 | 67.9% | 67.9% | +0.000 | -0.013 to +0.013 | $+10.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2424 | 44.8% | 38.0% | +0.068 | +0.050 to +0.085 | $+1642.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 934 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1251.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2100 -> **model is sharper**

## 3:30 left (5187 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5135 | 66.4% | 64.6% | +0.018 | +0.007 to +0.030 | $+945.75 | PASSES |
| Lean (bet the side BTC is on now) | 5141 | 72.7% | 72.0% | +0.007 | -0.004 to +0.019 | $+381.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2948 | 37.0% | 32.5% | +0.045 | +0.030 to +0.061 | $+1338.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 558 | 62.9% | 51.4% | +0.115 | +0.076 to +0.154 | $+643.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1875 -> **model is sharper**

## 3:00 left (5239 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5161 | 66.2% | 63.5% | +0.027 | +0.016 to +0.038 | $+1406.31 | PASSES |
| Lean (bet the side BTC is on now) | 5168 | 75.8% | 75.4% | +0.005 | -0.006 to +0.016 | $+247.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3302 | 32.0% | 27.9% | +0.041 | +0.027 to +0.054 | $+1342.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 187 | 84.0% | 72.2% | +0.118 | +0.065 to +0.171 | $+220.53 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1686 -> **model is sharper**

## 2:00 left (5279 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4919 | 61.8% | 59.7% | +0.021 | +0.011 to +0.031 | $+1042.01 | PASSES |
| Lean (bet the side BTC is on now) | 4837 | 82.5% | 80.2% | +0.022 | +0.012 to +0.032 | $+1074.28 | PASSES |
| Edge (model beats the ask by 3c+) | 3938 | 21.0% | 19.3% | +0.017 | +0.007 to +0.027 | $+661.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 138 | 92.0% | 73.1% | +0.189 | +0.143 to +0.235 | $+261.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1273 -> **market is sharper**

## 1:00 left (5234 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3889 | 49.4% | 46.4% | +0.030 | +0.020 to +0.039 | $+1153.37 | PASSES |
| Lean (bet the side BTC is on now) | 3219 | 86.8% | 81.8% | +0.050 | +0.038 to +0.061 | $+1598.10 | PASSES |
| Edge (model beats the ask by 3c+) | 4612 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1383.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5492, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5491, bias $-2.77, sd $32.74 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6334 | 3222 | 55% | 57% |
| 60%-70% | 5817 | 3497 | 65% | 70% |
| 70%-80% | 4627 | 3123 | 75% | 83% |
| 80%-90% | 9072 | 4125 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5478 | 25681 | 0.1545 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5526 (5478 with decision logging, v16+)
- Markets with a signal: 1656
- Alerts attempted: 774 · delivered: 758 · delivery failed: 16
- Simulated fills (quote available, size not verified): 198
- Expired alerts: 560 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 673 markets, would have won 458, +615.76 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 290 markets, would have won 234, +807.55 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 707/758 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5736 · valid comparisons: 5234
- Missing/untrusted: 110 sampling gaps (>6s hole or <20 samples), 354 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.78, typical gap $7.46, worst $359.05
- Coinbase would have named the wrong winner: 120/5234 (2.3%)
- Rounds settling within $10 of the target: 586, wrong winner 114 (19%)
- Rounds settling within $25 of the target: 1438, wrong winner 120 (8%)
- Rounds settling within $50 of the target: 2551, wrong winner 120 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 757 (goal: 300)
- Simulated paper trades: 198 · no-trade (expired/unconfirmed): 559
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 88/198 = 44% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -130.55 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 774
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 371/757 | 386 | 0 | +578.59 |
| 10s | 339/757 | 418 | 0 | +511.74 |
| 20s | 289/757 | 468 | 0 | +255.83 |
| 30s | 198/757 | 559 | 0 | -130.55 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 522 · loops: 861151 · loops over 5s: 53 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
