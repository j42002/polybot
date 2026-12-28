---
polybot_auto: true
updated: 2026-12-28 01:41 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-28 01:03 UTC | 42506 checkpoints logged | 38178 graded | 8634 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8586 settled rounds observed · 1143 alerts (1115 delivered) · **284 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 169/8199 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 843
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1575 on 8586 rounds -> model sharper
3. **Simulated profit after fees:** -311.49 on 284 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 284 trades at the live 0.11 coefficient -335.65 · zero fee -158.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 567/1115 · 10s 495/1115 · 20s 388/1115 · 30s 284/1115
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 823 runs, stalls over 5s 86/1357707 loops, longest BTC price gap 1162.7s · checks with no market quote 4214/42234 (book fallback used 14121) · bad close samples 182 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 284/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 284/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 685/1113 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 284 tickets at every delay (right 118/284): 5s -409.99 · 10s -416.59 · 20s -399.26 · 30s -311.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 282, of which right 193/282. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6886 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6839 | 66.0% | 65.3% | +0.007 | -0.004 to +0.017 | $+447.70 | NO EDGE |
| Lean (bet the side BTC is on now) | 6849 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+214.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3377 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2235.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1340 | 64.2% | 50.8% | +0.134 | +0.109 to +0.159 | $+1794.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2101 -> **model is sharper**

## 3:30 left (7333 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7270 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1209.97 | PASSES |
| Lean (bet the side BTC is on now) | 7285 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+569.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4132 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2003.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 830 | 62.5% | 50.8% | +0.117 | +0.085 to +0.149 | $+971.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1887 -> **model is sharper**

## 3:00 left (7528 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7433 | 66.0% | 63.4% | +0.026 | +0.016 to +0.035 | $+1910.11 | PASSES |
| Lean (bet the side BTC is on now) | 7449 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+532.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4636 | 32.1% | 28.4% | +0.037 | +0.025 to +0.048 | $+1699.31 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 268 | 85.4% | 72.1% | +0.134 | +0.091 to +0.176 | $+358.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1665 vs market 0.1687 -> **model is sharper**

## 2:00 left (8226 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7729 | 61.9% | 59.5% | +0.024 | +0.016 to +0.032 | $+1855.35 | PASSES |
| Lean (bet the side BTC is on now) | 7624 | 81.7% | 79.7% | +0.020 | +0.012 to +0.029 | $+1558.54 | PASSES |
| Edge (model beats the ask by 3c+) | 6110 | 22.4% | 20.1% | +0.023 | +0.014 to +0.031 | $+1389.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 240 | 90.0% | 72.2% | +0.178 | +0.139 to +0.216 | $+426.34 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1309 vs market 0.1311 -> **model is sharper**

## 1:00 left (8205 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6222 | 50.5% | 47.4% | +0.031 | +0.024 to +0.039 | $+1958.01 | PASSES |
| Lean (bet the side BTC is on now) | 5219 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2670.69 | PASSES |
| Edge (model beats the ask by 3c+) | 7221 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1947.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0836 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8600, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8598, bias $-1.33, sd $32.41 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9346 | 4799 | 55% | 57% |
| 60%-70% | 8483 | 5201 | 65% | 71% |
| 70%-80% | 6775 | 4658 | 75% | 83% |
| 80%-90% | 13563 | 6332 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8586 | 37998 | 0.154 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8634 (8586 with decision logging, v16+)
- Markets with a signal: 2451
- Alerts attempted: 1143 · delivered: 1115 · delivery failed: 28
- Simulated fills (quote available, size not verified): 284
- Expired alerts: 831 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 979 markets, would have won 675, +938.41 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 433 markets, would have won 347, +1169.83 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 56 markets, would have won 46, +101.88 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1060/1115 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9042 · valid comparisons: 8199
- Missing/untrusted: 182 sampling gaps (>6s hole or <20 samples), 623 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.97, worst $559.71
- Coinbase would have named the wrong winner: 169/8199 (2.1%)
- Rounds settling within $10 of the target: 1034, wrong winner 158 (15%)
- Rounds settling within $25 of the target: 2509, wrong winner 165 (7%)
- Rounds settling within $50 of the target: 4338, wrong winner 165 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1113 (goal: 300)
- Simulated paper trades: 284 · no-trade (expired/unconfirmed): 829
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/284 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -311.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1143
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 566/1113 | 547 | 0 | +696.26 |
| 10s | 494/1113 | 619 | 0 | +511.00 |
| 20s | 388/1113 | 725 | 0 | +20.71 |
| 30s | 284/1113 | 829 | 0 | -311.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 823 · loops: 1357707 · loops over 5s: 86 (0.01%)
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
