# polybot report

Updated 2026-12-15 06:19 UTC | 26176 checkpoints logged | 24866 graded | 5321 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5273 settled rounds observed · 751 alerts (736 delivered) · **193 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/5041 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 464
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5273 rounds -> model sharper
3. **Simulated profit after fees:** -136.83 on 193 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.37 to +0.95
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 193 trades at the live 0.11 coefficient -153.41 · zero fee -31.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 354/736 · 10s 324/736 · 20s 278/736 · 30s 193/736
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 501 runs, stalls over 5s 50/826510 loops, longest BTC price gap 21.8s · checks with no market quote 1198/25904 (book fallback used 9733) · bad close samples 105 · undelivered alerts 15 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 193/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 193/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 450/735 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 193 tickets at every delay (right 85/193): 5s -192.98 · 10s -199.17 · 20s -192.76 · 30s -136.83. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 161, of which right 111/161. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4720 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4680 | 66.2% | 65.6% | +0.006 | -0.007 to +0.019 | $+279.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 4683 | 67.8% | 67.8% | +0.000 | -0.013 to +0.013 | $+1.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2322 | 44.7% | 38.1% | +0.066 | +0.048 to +0.084 | $+1523.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 891 | 63.5% | 50.7% | +0.128 | +0.097 to +0.159 | $+1143.42 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2099 -> **model is sharper**

## 3:30 left (4984 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4932 | 66.4% | 64.5% | +0.019 | +0.007 to +0.031 | $+937.11 | PASSES |
| Lean (bet the side BTC is on now) | 4938 | 72.6% | 71.9% | +0.007 | -0.005 to +0.019 | $+349.71 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2831 | 37.4% | 32.7% | +0.046 | +0.031 to +0.062 | $+1312.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 547 | 62.7% | 51.5% | +0.112 | +0.073 to +0.151 | $+613.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1876 -> **model is sharper**

## 3:00 left (5038 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4961 | 66.3% | 63.5% | +0.028 | +0.017 to +0.039 | $+1394.76 | PASSES |
| Lean (bet the side BTC is on now) | 4968 | 75.7% | 75.3% | +0.005 | -0.007 to +0.016 | $+238.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3167 | 32.3% | 28.1% | +0.042 | +0.028 to +0.055 | $+1319.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 185 | 83.8% | 72.1% | +0.116 | +0.063 to +0.170 | $+215.32 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1687 -> **model is sharper**

## 2:00 left (5083 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4736 | 61.7% | 59.5% | +0.022 | +0.012 to +0.032 | $+1051.25 | PASSES |
| Lean (bet the side BTC is on now) | 4656 | 82.5% | 80.2% | +0.023 | +0.013 to +0.033 | $+1077.29 | PASSES |
| Edge (model beats the ask by 3c+) | 3796 | 21.1% | 19.4% | +0.017 | +0.007 to +0.028 | $+656.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 130 | 92.3% | 73.0% | +0.193 | +0.147 to +0.240 | $+251.28 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1272 -> **market is sharper**

## 1:00 left (5041 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3741 | 49.6% | 46.5% | +0.031 | +0.021 to +0.041 | $+1164.69 | PASSES |
| Lean (bet the side BTC is on now) | 3093 | 86.9% | 81.7% | +0.052 | +0.040 to +0.064 | $+1602.78 | PASSES |
| Edge (model beats the ask by 3c+) | 4436 | 14.7% | 11.7% | +0.030 | +0.022 to +0.037 | $+1325.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5287, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5286, bias $-2.85, sd $32.89 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6086 | 3098 | 55% | 57% |
| 60%-70% | 5579 | 3362 | 65% | 70% |
| 70%-80% | 4451 | 2999 | 75% | 83% |
| 80%-90% | 8739 | 3973 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5273 | 24686 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5321 (5273 with decision logging, v16+)
- Markets with a signal: 1596
- Alerts attempted: 751 · delivered: 736 · delivery failed: 15
- Simulated fills (quote available, size not verified): 193
- Expired alerts: 543 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 643 markets, would have won 437, +567.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 281 markets, would have won 225, +766.26 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 30 markets, would have won 22, +33.90 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 685/736 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5505 · valid comparisons: 5041
- Missing/untrusted: 105 sampling gaps (>6s hole or <20 samples), 321 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.85, typical gap $7.57, worst $359.05
- Coinbase would have named the wrong winner: 119/5041 (2.4%)
- Rounds settling within $10 of the target: 566, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1395, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2470, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 735 (goal: 300)
- Simulated paper trades: 193 · no-trade (expired/unconfirmed): 542
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/193 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -136.83 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 751
- Coinbase trade -> we received it: median 990 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 354/735 | 381 | 0 | +476.31 |
| 10s | 324/735 | 411 | 0 | +430.59 |
| 20s | 278/735 | 457 | 0 | +199.52 |
| 30s | 193/735 | 542 | 0 | -136.83 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 501 · loops: 826510 · loops over 5s: 50 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
