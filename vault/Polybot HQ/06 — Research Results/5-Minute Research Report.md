---
polybot_auto: true
updated: 2026-12-28 21:16 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-28 21:03 UTC | 43551 checkpoints logged | 38814 graded | 8843 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8795 settled rounds observed · 1151 alerts (1123 delivered) · **287 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 174/8399 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 873
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8795 rounds -> model sharper
3. **Simulated profit after fees:** -319.55 on 287 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.49 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 287 trades at the live 0.11 coefficient -344.01 · zero fee -164.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 572/1123 · 10s 500/1123 · 20s 392/1123 · 30s 288/1123
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 844 runs, stalls over 5s 86/1392356 loops, longest BTC price gap 1162.7s · checks with no market quote 4625/43279 (book fallback used 14221) · bad close samples 187 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 287/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 287/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1121 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 287 tickets at every delay (right 119/287): 5s -417.92 · 10s -424.54 · 20s -407.21 · 30s -319.55. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6947 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6899 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+412.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 6910 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+218.18 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3399 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2199.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1350 | 64.0% | 50.8% | +0.132 | +0.107 to +0.157 | $+1782.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7415 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7352 | 65.8% | 64.3% | +0.016 | +0.006 to +0.026 | $+1169.52 | PASSES |
| Lean (bet the side BTC is on now) | 7367 | 72.4% | 71.7% | +0.007 | -0.003 to +0.017 | $+540.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4164 | 38.3% | 33.4% | +0.049 | +0.036 to +0.062 | $+2049.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 837 | 62.6% | 50.9% | +0.117 | +0.085 to +0.149 | $+981.94 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1889 -> **model is sharper**

## 3:00 left (7627 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7531 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1945.97 | PASSES |
| Lean (bet the side BTC is on now) | 7547 | 75.7% | 74.9% | +0.007 | -0.002 to +0.016 | $+536.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4693 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1772.64 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 85.6% | 72.1% | +0.135 | +0.093 to +0.177 | $+365.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1687 -> **model is sharper**

## 2:00 left (8416 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7905 | 61.8% | 59.4% | +0.024 | +0.016 to +0.032 | $+1866.59 | PASSES |
| Lean (bet the side BTC is on now) | 7796 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1582.75 | PASSES |
| Edge (model beats the ask by 3c+) | 6255 | 22.5% | 20.1% | +0.024 | +0.015 to +0.032 | $+1482.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 247 | 89.9% | 72.2% | +0.177 | +0.139 to +0.215 | $+437.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1312 -> **model is sharper**

## 1:00 left (8409 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6375 | 50.5% | 47.3% | +0.032 | +0.024 to +0.039 | $+2033.65 | PASSES |
| Lean (bet the side BTC is on now) | 5347 | 86.7% | 81.6% | +0.051 | +0.042 to +0.060 | $+2720.89 | PASSES |
| Edge (model beats the ask by 3c+) | 7407 | 14.6% | 11.9% | +0.027 | +0.021 to +0.032 | $+1963.33 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0837 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8809, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8807, bias $-1.33, sd $32.13 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9470 | 4874 | 55% | 57% |
| 60%-70% | 8601 | 5287 | 65% | 71% |
| 70%-80% | 6890 | 4745 | 75% | 83% |
| 80%-90% | 13842 | 6475 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8795 | 38634 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8843 (8795 with decision logging, v16+)
- Markets with a signal: 2478
- Alerts attempted: 1151 · delivered: 1123 · delivery failed: 28
- Simulated fills (quote available, size not verified): 288
- Expired alerts: 835 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 993 markets, would have won 686, +957.55 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 437 markets, would have won 350, +1173.96 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 57 markets, would have won 47, +105.27 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1068/1123 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9272 · valid comparisons: 8399
- Missing/untrusted: 187 sampling gaps (>6s hole or <20 samples), 648 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.60, typical gap $14.79, worst $559.71
- Coinbase would have named the wrong winner: 174/8399 (2.1%)
- Rounds settling within $10 of the target: 1070, wrong winner 163 (15%)
- Rounds settling within $25 of the target: 2586, wrong winner 170 (7%)
- Rounds settling within $50 of the target: 4463, wrong winner 170 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1121 (goal: 300)
- Simulated paper trades: 287 · no-trade (expired/unconfirmed): 834
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 119/287 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -319.55 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1151
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 571/1121 | 550 | 0 | +686.70 |
| 10s | 499/1121 | 622 | 0 | +501.42 |
| 20s | 391/1121 | 730 | 0 | +12.76 |
| 30s | 287/1121 | 834 | 0 | -319.55 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 844 · loops: 1392356 · loops over 5s: 86 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
