---
polybot_auto: true
updated: 2027-01-01 02:54 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-01 02:54 UTC | 47728 checkpoints logged | 42016 graded | 9691 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9643 settled rounds observed · 1256 alerts (1220 delivered) · **319 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 193/9211 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 952
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1570 on 9643 rounds -> model sharper
3. **Simulated profit after fees:** -374.59 on 319 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.47 to +0.12
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 319 trades at the live 0.11 coefficient -401.75 · zero fee -202.86. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 637/1220 · 10s 558/1220 · 20s 425/1220 · 30s 319/1220
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 925 runs, stalls over 5s 98/1525964 loops, longest BTC price gap 1162.7s · checks with no market quote 5602/47456 (book fallback used 15074) · bad close samples 200 · undelivered alerts 36 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 319/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 319/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 741/1219 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 319 tickets at every delay (right 132/319): 5s -464.71 · 10s -474.55 · 20s -461.91 · 30s -374.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 318, of which right 213/318. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7442 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7394 | 65.9% | 65.3% | +0.006 | -0.004 to +0.016 | $+442.61 | NO EDGE |
| Lean (bet the side BTC is on now) | 7405 | 67.9% | 67.5% | +0.003 | -0.007 to +0.014 | $+245.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3642 | 45.1% | 38.6% | +0.065 | +0.050 to +0.079 | $+2357.78 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1457 | 63.8% | 50.7% | +0.130 | +0.106 to +0.155 | $+1900.70 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (7958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7894 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1233.08 | PASSES |
| Lean (bet the side BTC is on now) | 7909 | 72.4% | 71.6% | +0.008 | -0.001 to +0.018 | $+640.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4467 | 38.3% | 33.4% | +0.049 | +0.036 to +0.061 | $+2166.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 907 | 62.4% | 50.9% | +0.115 | +0.084 to +0.145 | $+1040.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1888 -> **model is sharper**

## 3:00 left (8207 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8107 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1972.31 | PASSES |
| Lean (bet the side BTC is on now) | 8121 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+653.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5055 | 32.4% | 28.5% | +0.038 | +0.028 to +0.049 | $+1945.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 292 | 85.6% | 72.2% | +0.134 | +0.094 to +0.175 | $+392.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1663 vs market 0.1687 -> **model is sharper**

## 2:00 left (9191 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8622 | 61.7% | 59.2% | +0.025 | +0.017 to +0.032 | $+2132.67 | PASSES |
| Lean (bet the side BTC is on now) | 8498 | 81.6% | 79.6% | +0.020 | +0.012 to +0.028 | $+1690.68 | PASSES |
| Edge (model beats the ask by 3c+) | 6863 | 22.5% | 20.2% | +0.024 | +0.016 to +0.032 | $+1640.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 275 | 90.2% | 72.2% | +0.180 | +0.144 to +0.215 | $+493.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1311 -> **model is sharper**

## 1:00 left (9218 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6978 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2245.41 | PASSES |
| Lean (bet the side BTC is on now) | 5853 | 86.4% | 81.4% | +0.051 | +0.042 to +0.059 | $+2967.65 | PASSES |
| Edge (model beats the ask by 3c+) | 8122 | 14.8% | 12.0% | +0.028 | +0.022 to +0.033 | $+2237.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0845 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9657, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9655, bias $-1.41, sd $31.11 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10226 | 5280 | 55% | 57% |
| 60%-70% | 9253 | 5688 | 65% | 70% |
| 70%-80% | 7456 | 5148 | 75% | 83% |
| 80%-90% | 15070 | 7082 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9643 | 41836 | 0.1535 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9691 (9643 with decision logging, v16+)
- Markets with a signal: 2686
- Alerts attempted: 1256 · delivered: 1220 · delivery failed: 36
- Simulated fills (quote available, size not verified): 319
- Expired alerts: 901 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1081 markets, would have won 752, +1075.12 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 463 markets, would have won 371, +1249.18 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1162/1220 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10163 · valid comparisons: 9211
- Missing/untrusted: 200 sampling gaps (>6s hole or <20 samples), 714 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.67, typical gap $14.20, worst $559.71
- Coinbase would have named the wrong winner: 193/9211 (2.1%)
- Rounds settling within $10 of the target: 1202, wrong winner 179 (15%)
- Rounds settling within $25 of the target: 2868, wrong winner 189 (7%)
- Rounds settling within $50 of the target: 4944, wrong winner 189 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1219 (goal: 300)
- Simulated paper trades: 319 · no-trade (expired/unconfirmed): 900
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 132/319 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -374.59 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1256
- Coinbase trade -> we received it: median 1008 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 637/1219 | 582 | 0 | +654.33 |
| 10s | 558/1219 | 661 | 0 | +463.67 |
| 20s | 425/1219 | 794 | 0 | -24.75 |
| 30s | 319/1219 | 900 | 0 | -374.59 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 925 · loops: 1525964 · loops over 5s: 98 (0.01%)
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
