# polybot report

Updated 2026-12-14 19:53 UTC | 25600 checkpoints logged | 24292 graded | 5202 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5154 settled rounds observed · 743 alerts (729 delivered) · **192 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 119/4928 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 456
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1583 on 5154 rounds -> model sharper
3. **Simulated profit after fees:** -126.18 on 192 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.32 to +1.01
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 192 trades at the live 0.11 coefficient -142.66 · zero fee -21.90. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 350/729 · 10s 321/729 · 20s 275/729 · 30s 192/729
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 490 runs, stalls over 5s 49/808365 loops, longest BTC price gap 21.8s · checks with no market quote 1197/25328 (book fallback used 9487) · bad close samples 103 · undelivered alerts 14 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 192/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 192/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 445/728 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 192 tickets at every delay (right 85/192): 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 158, of which right 108/158. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (4604 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4564 | 66.0% | 65.6% | +0.005 | -0.009 to +0.018 | $+211.69 | NO EDGE |
| Lean (bet the side BTC is on now) | 4567 | 67.9% | 67.8% | +0.001 | -0.012 to +0.014 | $+49.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2278 | 44.9% | 38.1% | +0.068 | +0.049 to +0.086 | $+1541.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 878 | 63.4% | 50.6% | +0.128 | +0.097 to +0.159 | $+1124.33 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2101 -> **model is sharper**

## 3:30 left (4868 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4816 | 66.3% | 64.4% | +0.019 | +0.006 to +0.031 | $+895.64 | PASSES |
| Lean (bet the side BTC is on now) | 4822 | 72.5% | 71.9% | +0.007 | -0.006 to +0.019 | $+319.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2770 | 37.7% | 32.8% | +0.048 | +0.032 to +0.064 | $+1330.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 539 | 62.9% | 51.5% | +0.114 | +0.074 to +0.153 | $+613.71 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1880 -> **model is sharper**

## 3:00 left (4922 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4845 | 66.4% | 63.5% | +0.029 | +0.017 to +0.040 | $+1387.06 | PASSES |
| Lean (bet the side BTC is on now) | 4852 | 75.7% | 75.2% | +0.004 | -0.007 to +0.016 | $+213.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3098 | 32.4% | 28.2% | +0.042 | +0.028 to +0.056 | $+1312.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 183 | 83.6% | 72.2% | +0.115 | +0.060 to +0.169 | $+209.61 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1656 vs market 0.1689 -> **model is sharper**

## 2:00 left (4969 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4625 | 61.6% | 59.4% | +0.022 | +0.012 to +0.032 | $+1022.69 | PASSES |
| Lean (bet the side BTC is on now) | 4548 | 82.7% | 80.3% | +0.024 | +0.013 to +0.034 | $+1083.11 | PASSES |
| Edge (model beats the ask by 3c+) | 3710 | 21.1% | 19.4% | +0.017 | +0.006 to +0.027 | $+616.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 127 | 92.1% | 73.1% | +0.190 | +0.143 to +0.238 | $+241.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1269 -> **market is sharper**

## 1:00 left (4929 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3656 | 49.6% | 46.6% | +0.030 | +0.020 to +0.040 | $+1108.63 | PASSES |
| Lean (bet the side BTC is on now) | 3024 | 86.9% | 81.7% | +0.052 | +0.040 to +0.064 | $+1579.16 | PASSES |
| Edge (model beats the ask by 3c+) | 4339 | 14.6% | 11.7% | +0.029 | +0.022 to +0.037 | $+1261.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5168, bias $-0.01, sd $0.23 (set BASIS_SD near 0)
- spot at open: n=5167, bias $-2.91, sd $33.06 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5934 | 3028 | 55% | 57% |
| 60%-70% | 5458 | 3291 | 65% | 70% |
| 70%-80% | 4349 | 2929 | 75% | 83% |
| 80%-90% | 8540 | 3884 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5154 | 24112 | 0.1544 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5202 (5154 with decision logging, v16+)
- Markets with a signal: 1572
- Alerts attempted: 743 · delivered: 729 · delivery failed: 14
- Simulated fills (quote available, size not verified): 192
- Expired alerts: 537 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 630 markets, would have won 428, +553.91 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 278 markets, would have won 223, +762.56 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 29 markets, would have won 21, +31.10 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 678/729 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 5384 · valid comparisons: 4928
- Missing/untrusted: 103 sampling gaps (>6s hole or <20 samples), 315 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.92, typical gap $7.63, worst $359.05
- Coinbase would have named the wrong winner: 119/4928 (2.4%)
- Rounds settling within $10 of the target: 557, wrong winner 113 (20%)
- Rounds settling within $25 of the target: 1372, wrong winner 119 (9%)
- Rounds settling within $50 of the target: 2418, wrong winner 119 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 728 (goal: 300)
- Simulated paper trades: 192 · no-trade (expired/unconfirmed): 536
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 85/192 = 44% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -126.18 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 743
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 71 ms (worst 385)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 350/728 | 378 | 0 | +446.58 |
| 10s | 321/728 | 407 | 0 | +408.34 |
| 20s | 275/728 | 453 | 0 | +177.27 |
| 30s | 192/728 | 536 | 0 | -126.18 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 490 · loops: 808365 · loops over 5s: 49 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
