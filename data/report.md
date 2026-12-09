# polybot report

Updated 2026-12-09 16:34 UTC | 18974 checkpoints logged | 18277 graded | 3866 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3818 settled rounds observed · 571 alerts (563 delivered) · **147 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 92/3648 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 306
2. **Model vs market accuracy (Brier, lower is better):** model 0.1544 vs market 0.1584 on 3818 rounds -> model sharper
3. **Simulated profit after fees:** -153.97 on 147 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.96 to +0.86
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 147 trades at the live 0.11 coefficient -166.61 · zero fee -74.07. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 258/563 · 10s 239/563 · 20s 202/563 · 30s 147/563
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 360 runs, stalls over 5s 33/593908 loops, longest BTC price gap 21.8s · checks with no market quote 585/18702 (book fallback used 7181) · bad close samples 75 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 147/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 147/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 342/562 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 147 tickets at every delay (right 62/147): 5s -190.00 · 10s -197.63 · 20s -183.57 · 30s -153.97. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 111, of which right 77/111. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3488 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3451 | 66.4% | 65.5% | +0.008 | -0.007 to +0.024 | $+290.83 | NO EDGE |
| Lean (bet the side BTC is on now) | 3454 | 67.9% | 67.6% | +0.002 | -0.013 to +0.017 | $+75.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1755 | 45.1% | 38.2% | +0.069 | +0.048 to +0.090 | $+1213.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 696 | 63.1% | 50.6% | +0.125 | +0.090 to +0.161 | $+871.26 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2115 -> **model is sharper**

## 3:30 left (3695 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3647 | 66.6% | 64.5% | +0.021 | +0.007 to +0.035 | $+764.72 | PASSES |
| Lean (bet the side BTC is on now) | 3653 | 73.0% | 71.8% | +0.012 | -0.002 to +0.026 | $+441.42 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2126 | 37.6% | 32.9% | +0.047 | +0.029 to +0.065 | $+1001.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 412 | 62.6% | 51.3% | +0.113 | +0.067 to +0.158 | $+464.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1866 -> **model is sharper**

## 3:00 left (3719 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3653 | 67.0% | 64.0% | +0.030 | +0.017 to +0.043 | $+1094.81 | PASSES |
| Lean (bet the side BTC is on now) | 3657 | 75.9% | 75.4% | +0.005 | -0.008 to +0.018 | $+185.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2362 | 31.7% | 28.0% | +0.037 | +0.021 to +0.052 | $+862.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 146 | 87.7% | 72.3% | +0.154 | +0.100 to +0.209 | $+225.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1646 vs market 0.1670 -> **model is sharper**

## 2:00 left (3715 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3429 | 61.1% | 59.0% | +0.022 | +0.010 to +0.034 | $+738.06 | PASSES |
| Lean (bet the side BTC is on now) | 3361 | 82.2% | 80.3% | +0.020 | +0.007 to +0.032 | $+657.49 | PASSES |
| Edge (model beats the ask by 3c+) | 2796 | 20.7% | 19.2% | +0.016 | +0.004 to +0.028 | $+443.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 93 | 90.3% | 73.1% | +0.173 | +0.112 to +0.233 | $+160.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1270 -> **market is sharper**

## 1:00 left (3660 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2689 | 49.5% | 45.9% | +0.035 | +0.024 to +0.047 | $+948.20 | PASSES |
| Lean (bet the side BTC is on now) | 2199 | 86.5% | 81.4% | +0.051 | +0.037 to +0.065 | $+1124.34 | PASSES |
| Edge (model beats the ask by 3c+) | 3229 | 14.7% | 11.7% | +0.031 | +0.022 to +0.039 | $+985.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0808 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3835, bias $-0.01, sd $0.27 (set BASIS_SD near 0)
- spot at open: n=3834, bias $-4.19, sd $36.49 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4492 | 2270 | 55% | 57% |
| 60%-70% | 4039 | 2442 | 65% | 70% |
| 70%-80% | 3260 | 2187 | 75% | 82% |
| 80%-90% | 6475 | 2888 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3818 | 18097 | 0.1544 | 0.1584 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3866 (3818 with decision logging, v16+)
- Markets with a signal: 1223
- Alerts attempted: 571 · delivered: 563 · delivery failed: 8
- Simulated fills (quote available, size not verified): 147
- Expired alerts: 416 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 488 markets, would have won 332, +432.41 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 229 markets, would have won 183, +630.09 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 21 markets, would have won 14, +11.04 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 522/563 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3954 · valid comparisons: 3648
- Missing/untrusted: 75 sampling gaps (>6s hole or <20 samples), 199 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.48, typical gap $8.14, worst $359.05
- Coinbase would have named the wrong winner: 92/3648 (2.5%)
- Rounds settling within $10 of the target: 373, wrong winner 86 (23%)
- Rounds settling within $25 of the target: 939, wrong winner 92 (10%)
- Rounds settling within $50 of the target: 1670, wrong winner 92 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 562 (goal: 300)
- Simulated paper trades: 147 · no-trade (expired/unconfirmed): 415
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 62/147 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -153.97 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 571
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1592 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 258/562 | 304 | 0 | +261.05 |
| 10s | 239/562 | 323 | 0 | +217.61 |
| 20s | 202/562 | 360 | 0 | +34.77 |
| 30s | 147/562 | 415 | 0 | -153.97 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 360 · loops: 593908 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
