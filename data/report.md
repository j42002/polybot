# polybot report

Updated 2026-12-14 08:30 UTC | 24975 checkpoints logged | 23678 graded | 5074 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5026 settled rounds observed · 737 alerts (723 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 117/4807 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 445
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1582 on 5026 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 347/723 · 10s 319/723 · 20s 273/723 · 30s 192/723
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 478 runs, stalls over 5s 47/788569 loops, longest BTC price gap 21.8s · checks with no market quote 1184/24703 (book fallback used 9197) · bad close samples 100 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 441/722 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 155, of which right 106/155. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4483 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4443 | 65.9% | 65.5% | +0.005 | -0.009 to +0.018 | $+200.56 | NO EDGE |
| Lean (bet the side BTC is on now) | 4446 | 67.9% | 67.7% | +0.002 | -0.012 to +0.015 | $+79.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2228 | 45.1% | 38.2% | +0.068 | +0.050 to +0.087 | $+1519.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 868 | 63.4% | 50.6% | +0.128 | +0.096 to +0.159 | $+1108.21 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2106 -> **model is sharper**

## 3:30 left (4744 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4692 | 66.3% | 64.3% | +0.020 | +0.008 to +0.032 | $+938.54 | PASSES |
| Lean (bet the side BTC is on now) | 4698 | 72.7% | 71.8% | +0.009 | -0.003 to +0.021 | $+424.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2704 | 38.0% | 33.0% | +0.050 | +0.034 to +0.066 | $+1355.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 529 | 62.9% | 51.5% | +0.114 | +0.074 to +0.154 | $+604.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1835 vs market 0.1879 -> **model is sharper**

## 3:00 left (4798 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4721 | 66.3% | 63.4% | +0.029 | +0.018 to +0.041 | $+1385.79 | PASSES |
| Lean (bet the side BTC is on now) | 4728 | 75.8% | 75.2% | +0.006 | -0.006 to +0.018 | $+288.27 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3025 | 32.5% | 28.3% | +0.042 | +0.028 to +0.056 | $+1284.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 179 | 84.4% | 72.1% | +0.122 | +0.069 to +0.176 | $+219.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1686 -> **model is sharper**

## 2:00 left (4846 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4509 | 61.6% | 59.4% | +0.022 | +0.011 to +0.032 | $+981.92 | PASSES |
| Lean (bet the side BTC is on now) | 4434 | 82.7% | 80.2% | +0.025 | +0.014 to +0.035 | $+1104.83 | PASSES |
| Edge (model beats the ask by 3c+) | 3617 | 21.0% | 19.5% | +0.015 | +0.004 to +0.026 | $+542.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 126 | 92.1% | 73.0% | +0.190 | +0.142 to +0.238 | $+239.76 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1264 -> **market is sharper**

## 1:00 left (4807 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3571 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1056.99 | PASSES |
| Lean (bet the side BTC is on now) | 2956 | 86.9% | 81.7% | +0.053 | +0.041 to +0.064 | $+1552.13 | PASSES |
| Edge (model beats the ask by 3c+) | 4230 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1223.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0815 vs market 0.0885 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5040, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5039, bias $-3.03, sd $33.35 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5822 | 2964 | 55% | 57% |
| 60%-70% | 5301 | 3201 | 65% | 71% |
| 70%-80% | 4242 | 2856 | 75% | 83% |
| 80%-90% | 8302 | 3781 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5026 | 23498 | 0.1544 | 0.1582 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5074 (5026 with decision logging, v16+)
- Markets with a signal: 1548
- Alerts attempted: 737 · delivered: 723 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 531 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 614 markets, would have won 418, +545.48 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 275 markets, would have won 221, +760.92 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 672/723 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5252 · valid comparisons: 4807
- Missing/untrusted: 100 sampling gaps (>6s hole or <20 samples), 307 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.02, typical gap $7.68, worst $359.05
- Coinbase would have named the wrong winner: 117/4807 (2.4%)
- Rounds settling within $10 of the target: 540, wrong winner 111 (21%)
- Rounds settling within $25 of the target: 1341, wrong winner 117 (9%)
- Rounds settling within $50 of the target: 2365, wrong winner 117 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 722 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 530
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 737
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 347/722 | 375 | 0 | +438.41 |
| 10s | 319/722 | 403 | 0 | +406.19 |
| 20s | 273/722 | 449 | 0 | +175.12 |
| 30s | 192/722 | 530 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 478 · loops: 788569 · loops over 5s: 47 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
