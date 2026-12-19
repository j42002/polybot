# polybot report

Updated 2026-12-19 08:07 UTC | 31295 checkpoints logged | 29163 graded | 6364 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6316 settled rounds observed · 844 alerts (828 delivered) · **218 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6031 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 604
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 6316 rounds -> model sharper
3. **Simulated profit after fees:** -204.89 on 218 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.51 to +0.63
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 218 trades at the live 0.11 coefficient -223.69 · zero fee -85.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 412/828 · 10s 372/828 · 20s 312/828 · 30s 218/828
5. **Max drawdown:** -253.02
6. **Loop health and missing data:** 604 runs, stalls over 5s 60/996438 loops, longest BTC price gap 21.8s · checks with no market quote 2019/31023 (book fallback used 11088) · bad close samples 127 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 218/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 218/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 510/827 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 218 tickets at every delay (right 93/218): 5s -272.91 · 10s -280.48 · 20s -274.02 · 30s -204.89. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 194, of which right 136/194. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5443 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5403 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+185.43 | NO EDGE |
| Lean (bet the side BTC is on now) | 5406 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+125.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2663 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1655.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1018 | 63.7% | 50.6% | +0.130 | +0.101 to +0.159 | $+1328.05 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2089 -> **model is sharper**

## 3:30 left (5749 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5696 | 65.9% | 64.6% | +0.013 | +0.002 to +0.024 | $+736.19 | PASSES |
| Lean (bet the side BTC is on now) | 5702 | 72.8% | 72.0% | +0.007 | -0.004 to +0.018 | $+412.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3254 | 37.0% | 32.5% | +0.045 | +0.031 to +0.060 | $+1478.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 613 | 63.3% | 51.0% | +0.123 | +0.086 to +0.160 | $+752.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1876 -> **model is sharper**

## 3:00 left (5840 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5759 | 66.2% | 63.7% | +0.025 | +0.015 to +0.036 | $+1458.13 | PASSES |
| Lean (bet the side BTC is on now) | 5767 | 75.9% | 75.4% | +0.005 | -0.005 to +0.016 | $+300.65 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3662 | 31.6% | 27.9% | +0.037 | +0.025 to +0.050 | $+1370.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 211 | 84.4% | 72.3% | +0.121 | +0.071 to +0.170 | $+254.78 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1679 -> **model is sharper**

## 2:00 left (6096 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5694 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1323.13 | PASSES |
| Lean (bet the side BTC is on now) | 5602 | 82.6% | 80.3% | +0.023 | +0.014 to +0.033 | $+1295.88 | PASSES |
| Edge (model beats the ask by 3c+) | 4568 | 21.3% | 19.4% | +0.019 | +0.009 to +0.029 | $+867.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 167 | 91.6% | 72.8% | +0.188 | +0.145 to +0.231 | $+314.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1273 vs market 0.1276 -> **model is sharper**

## 1:00 left (6035 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4501 | 49.3% | 46.3% | +0.029 | +0.020 to +0.038 | $+1310.44 | PASSES |
| Lean (bet the side BTC is on now) | 3733 | 86.9% | 81.9% | +0.050 | +0.039 to +0.061 | $+1864.54 | PASSES |
| Edge (model beats the ask by 3c+) | 5318 | 14.7% | 11.8% | +0.030 | +0.023 to +0.037 | $+1588.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6330, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6329, bias $-2.46, sd $31.82 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7054 | 3618 | 55% | 58% |
| 60%-70% | 6522 | 3950 | 65% | 70% |
| 70%-80% | 5206 | 3533 | 75% | 83% |
| 80%-90% | 10370 | 4758 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6316 | 28983 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6364 (6316 with decision logging, v16+)
- Markets with a signal: 1833
- Alerts attempted: 844 · delivered: 828 · delivery failed: 16
- Simulated fills (quote available, size not verified): 218
- Expired alerts: 610 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 760 markets, would have won 524, +741.36 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 320 markets, would have won 256, +865.24 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 777/828 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6635 · valid comparisons: 6031
- Missing/untrusted: 127 sampling gaps (>6s hole or <20 samples), 439 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.66, typical gap $7.03, worst $359.05
- Coinbase would have named the wrong winner: 127/6031 (2.1%)
- Rounds settling within $10 of the target: 676, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1664, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2957, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 827 (goal: 300)
- Simulated paper trades: 218 · no-trade (expired/unconfirmed): 609
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/218 = 43% vs break-even 44.7% (price paid + fee)
- Paper P&L after fees: -204.89 at $10 a trade · max drawdown: -253.02

## Ticket speed (measured, not assumed)

- Tickets: 844
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 412/827 | 415 | 0 | +576.62 |
| 10s | 372/827 | 455 | 0 | +467.39 |
| 20s | 312/827 | 515 | 0 | +157.23 |
| 30s | 218/827 | 609 | 0 | -204.89 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 604 · loops: 996438 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
