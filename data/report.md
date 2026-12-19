# polybot report

Updated 2026-12-19 13:50 UTC | 31612 checkpoints logged | 29384 graded | 6428 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6380 settled rounds observed · 850 alerts (834 delivered) · **219 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6094 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 607
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 6380 rounds -> model sharper
3. **Simulated profit after fees:** -215.38 on 219 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.55 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 219 trades at the live 0.11 coefficient -234.26 · zero fee -95.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 415/834 · 10s 373/834 · 20s 313/834 · 30s 219/834
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 610 runs, stalls over 5s 60/1006338 loops, longest BTC price gap 21.8s · checks with no market quote 2118/31340 (book fallback used 11117) · bad close samples 128 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 219/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 219/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 512/833 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 219 tickets at every delay (right 93/219): 5s -283.40 · 10s -290.97 · 20s -284.51 · 30s -215.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5468 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5428 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+168.32 | NO EDGE |
| Lean (bet the side BTC is on now) | 5431 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+120.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2675 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1655.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1025 | 63.5% | 50.6% | +0.129 | +0.101 to +0.158 | $+1326.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2089 -> **model is sharper**

## 3:30 left (5782 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5729 | 65.8% | 64.6% | +0.012 | +0.001 to +0.024 | $+713.91 | PASSES |
| Lean (bet the side BTC is on now) | 5735 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+405.93 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3273 | 37.0% | 32.5% | +0.045 | +0.030 to +0.059 | $+1458.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 618 | 63.1% | 51.0% | +0.121 | +0.084 to +0.158 | $+745.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1876 -> **model is sharper**

## 3:00 left (5878 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5797 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1431.77 | PASSES |
| Lean (bet the side BTC is on now) | 5805 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+271.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3688 | 31.6% | 27.8% | +0.038 | +0.025 to +0.051 | $+1402.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 84.0% | 72.3% | +0.117 | +0.068 to +0.167 | $+249.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1654 vs market 0.1681 -> **model is sharper**

## 2:00 left (6159 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5753 | 61.9% | 59.5% | +0.024 | +0.015 to +0.033 | $+1374.15 | PASSES |
| Lean (bet the side BTC is on now) | 5661 | 82.4% | 80.3% | +0.022 | +0.012 to +0.031 | $+1237.05 | PASSES |
| Edge (model beats the ask by 3c+) | 4613 | 21.4% | 19.5% | +0.019 | +0.010 to +0.029 | $+894.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 91.8% | 72.8% | +0.190 | +0.148 to +0.232 | $+322.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1278 -> **model is sharper**

## 1:00 left (6097 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4548 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1334.07 | PASSES |
| Lean (bet the side BTC is on now) | 3776 | 86.9% | 81.9% | +0.050 | +0.040 to +0.061 | $+1899.98 | PASSES |
| Edge (model beats the ask by 3c+) | 5371 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1621.34 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6394, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6393, bias $-2.44, sd $31.70 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7098 | 3645 | 55% | 57% |
| 60%-70% | 6568 | 3983 | 65% | 70% |
| 70%-80% | 5241 | 3559 | 75% | 83% |
| 80%-90% | 10466 | 4798 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6380 | 29204 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6428 (6380 with decision logging, v16+)
- Markets with a signal: 1848
- Alerts attempted: 850 · delivered: 834 · delivery failed: 16
- Simulated fills (quote available, size not verified): 219
- Expired alerts: 615 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 767 markets, would have won 529, +748.72 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 324 markets, would have won 258, +863.83 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 783/834 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6701 · valid comparisons: 6094
- Missing/untrusted: 128 sampling gaps (>6s hole or <20 samples), 441 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.64, typical gap $6.99, worst $359.05
- Coinbase would have named the wrong winner: 127/6094 (2.1%)
- Rounds settling within $10 of the target: 691, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1696, wrong winner 127 (7%)
- Rounds settling within $50 of the target: 3002, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 833 (goal: 300)
- Simulated paper trades: 219 · no-trade (expired/unconfirmed): 614
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/219 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -215.38 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 850
- Coinbase trade -> we received it: median 994 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 415/833 | 418 | 0 | +545.27 |
| 10s | 373/833 | 460 | 0 | +456.90 |
| 20s | 313/833 | 520 | 0 | +146.74 |
| 30s | 219/833 | 614 | 0 | -215.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 610 · loops: 1006338 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
