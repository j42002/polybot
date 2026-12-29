# polybot report

Updated 2026-12-29 08:11 UTC | 44121 checkpoints logged | 39249 graded | 8959 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8911 settled rounds observed · 1167 alerts (1135 delivered) · **290 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 175/8508 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 885
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8911 rounds -> model sharper
3. **Simulated profit after fees:** -329.49 on 290 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.51 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 290 trades at the live 0.11 coefficient -354.21 · zero fee -173.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 580/1135 · 10s 507/1135 · 20s 395/1135 · 30s 290/1135
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 855 runs, stalls over 5s 91/1410488 loops, longest BTC price gap 1162.7s · checks with no market quote 4759/43849 (book fallback used 14330) · bad close samples 189 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 290/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 290/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 694/1134 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 290 tickets at every delay (right 120/290): 5s -427.90 · 10s -434.52 · 20s -417.15 · 30s -329.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 290, of which right 197/290. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7014 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6966 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+417.17 | NO EDGE |
| Lean (bet the side BTC is on now) | 6977 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+221.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3432 | 45.0% | 38.6% | +0.065 | +0.050 to +0.079 | $+2214.09 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1363 | 63.8% | 50.8% | +0.131 | +0.106 to +0.156 | $+1781.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (7487 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7424 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1206.35 | PASSES |
| Lean (bet the side BTC is on now) | 7439 | 72.5% | 71.7% | +0.007 | -0.002 to +0.017 | $+552.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4208 | 38.3% | 33.3% | +0.050 | +0.037 to +0.062 | $+2086.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 847 | 62.8% | 50.8% | +0.120 | +0.088 to +0.151 | $+1013.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1889 -> **model is sharper**

## 3:00 left (7709 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7612 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1987.73 | PASSES |
| Lean (bet the side BTC is on now) | 7628 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+604.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4743 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1816.32 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 85.8% | 72.2% | +0.136 | +0.095 to +0.178 | $+375.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8520 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7998 | 61.7% | 59.3% | +0.024 | +0.016 to +0.032 | $+1888.85 | PASSES |
| Lean (bet the side BTC is on now) | 7885 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1595.61 | PASSES |
| Edge (model beats the ask by 3c+) | 6341 | 22.5% | 20.1% | +0.024 | +0.016 to +0.032 | $+1537.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 252 | 90.1% | 72.1% | +0.179 | +0.142 to +0.217 | $+451.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1312 -> **model is sharper**

## 1:00 left (8519 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6457 | 50.4% | 47.2% | +0.032 | +0.024 to +0.039 | $+2052.63 | PASSES |
| Lean (bet the side BTC is on now) | 5413 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2711.32 | PASSES |
| Edge (model beats the ask by 3c+) | 7505 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+2027.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8925, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8923, bias $-1.36, sd $31.96 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9571 | 4924 | 55% | 57% |
| 60%-70% | 8684 | 5338 | 65% | 71% |
| 70%-80% | 6948 | 4789 | 75% | 83% |
| 80%-90% | 14035 | 6567 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8911 | 39069 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8959 (8911 with decision logging, v16+)
- Markets with a signal: 2506
- Alerts attempted: 1167 · delivered: 1135 · delivery failed: 32
- Simulated fills (quote available, size not verified): 290
- Expired alerts: 845 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1004 markets, would have won 697, +993.66 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 440 markets, would have won 353, +1188.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 58 markets, would have won 48, +109.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1080/1135 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9393 · valid comparisons: 8508
- Missing/untrusted: 189 sampling gaps (>6s hole or <20 samples), 658 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.70, worst $559.71
- Coinbase would have named the wrong winner: 175/8508 (2.1%)
- Rounds settling within $10 of the target: 1093, wrong winner 164 (15%)
- Rounds settling within $25 of the target: 2631, wrong winner 171 (6%)
- Rounds settling within $50 of the target: 4534, wrong winner 171 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1134 (goal: 300)
- Simulated paper trades: 290 · no-trade (expired/unconfirmed): 844
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 120/290 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -329.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1167
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 580/1134 | 554 | 0 | +668.05 |
| 10s | 507/1134 | 627 | 0 | +474.69 |
| 20s | 395/1134 | 739 | 0 | +11.24 |
| 30s | 290/1134 | 844 | 0 | -329.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 855 · loops: 1410488 · loops over 5s: 91 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
