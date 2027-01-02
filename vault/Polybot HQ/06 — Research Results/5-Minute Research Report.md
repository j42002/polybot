---
polybot_auto: true
updated: 2027-01-02 00:48 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-02 00:47 UTC | 48931 checkpoints logged | 42894 graded | 9932 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9884 settled rounds observed · 1282 alerts (1245 delivered) · **328 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 199/9443 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 973
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1568 on 9884 rounds -> model sharper
3. **Simulated profit after fees:** -313.51 on 328 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.24 to +0.33
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 328 trades at the live 0.11 coefficient -341.38 · zero fee -137.19. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 655/1245 · 10s 572/1245 · 20s 435/1245 · 30s 328/1245
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 948 runs, stalls over 5s 99/1563910 loops, longest BTC price gap 1162.7s · checks with no market quote 5923/48659 (book fallback used 15305) · bad close samples 204 · undelivered alerts 37 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 328/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 328/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 758/1244 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 328 tickets at every delay (right 139/328): 5s -399.22 · 10s -409.06 · 20s -399.33 · 30s -313.51. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 327, of which right 219/327. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7570 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7522 | 65.9% | 65.3% | +0.006 | -0.004 to +0.017 | $+467.80 | NO EDGE |
| Lean (bet the side BTC is on now) | 7533 | 68.0% | 67.5% | +0.005 | -0.006 to +0.015 | $+341.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3708 | 45.0% | 38.6% | +0.064 | +0.050 to +0.078 | $+2377.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1479 | 63.8% | 50.7% | +0.130 | +0.106 to +0.154 | $+1925.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2094 -> **model is sharper**

## 3:30 left (8103 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8038 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1260.91 | PASSES |
| Lean (bet the side BTC is on now) | 8054 | 72.5% | 71.6% | +0.009 | -0.001 to +0.018 | $+695.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4560 | 38.2% | 33.4% | +0.049 | +0.036 to +0.061 | $+2212.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 923 | 62.6% | 50.9% | +0.118 | +0.087 to +0.148 | $+1084.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1889 -> **model is sharper**

## 3:00 left (8364 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8263 | 65.8% | 63.5% | +0.023 | +0.014 to +0.032 | $+1897.11 | PASSES |
| Lean (bet the side BTC is on now) | 8278 | 75.6% | 74.9% | +0.008 | -0.001 to +0.017 | $+657.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5165 | 32.3% | 28.5% | +0.038 | +0.027 to +0.049 | $+1950.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1665 vs market 0.1687 -> **model is sharper**

## 2:00 left (9407 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8826 | 61.7% | 59.2% | +0.024 | +0.017 to +0.032 | $+2140.85 | PASSES |
| Lean (bet the side BTC is on now) | 8701 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1697.79 | PASSES |
| Edge (model beats the ask by 3c+) | 7050 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1637.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 280 | 90.0% | 72.2% | +0.178 | +0.143 to +0.214 | $+499.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1312 vs market 0.1313 -> **model is sharper**

## 1:00 left (9450 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7160 | 50.4% | 47.3% | +0.031 | +0.024 to +0.038 | $+2243.55 | PASSES |
| Lean (bet the side BTC is on now) | 6008 | 86.4% | 81.4% | +0.050 | +0.042 to +0.059 | $+3024.92 | PASSES |
| Edge (model beats the ask by 3c+) | 8335 | 14.7% | 12.0% | +0.027 | +0.021 to +0.032 | $+2247.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0848 vs market 0.0900 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9898, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9896, bias $-1.52, sd $30.95 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10443 | 5394 | 55% | 57% |
| 60%-70% | 9455 | 5811 | 65% | 71% |
| 70%-80% | 7634 | 5260 | 75% | 83% |
| 80%-90% | 15351 | 7239 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9884 | 42714 | 0.1535 | 0.1568 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9932 (9884 with decision logging, v16+)
- Markets with a signal: 2729
- Alerts attempted: 1282 · delivered: 1245 · delivery failed: 37
- Simulated fills (quote available, size not verified): 328
- Expired alerts: 917 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1089 markets, would have won 758, +1086.03 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 471 markets, would have won 376, +1260.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1187/1245 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10416 · valid comparisons: 9443
- Missing/untrusted: 204 sampling gaps (>6s hole or <20 samples), 731 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.73, typical gap $14.04, worst $559.71
- Coinbase would have named the wrong winner: 199/9443 (2.1%)
- Rounds settling within $10 of the target: 1256, wrong winner 184 (15%)
- Rounds settling within $25 of the target: 2984, wrong winner 195 (7%)
- Rounds settling within $50 of the target: 5123, wrong winner 195 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1244 (goal: 300)
- Simulated paper trades: 328 · no-trade (expired/unconfirmed): 916
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 139/328 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -313.51 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1282
- Coinbase trade -> we received it: median 1012 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 655/1244 | 589 | 0 | +742.12 |
| 10s | 572/1244 | 672 | 0 | +534.90 |
| 20s | 435/1244 | 809 | 0 | +48.17 |
| 30s | 328/1244 | 916 | 0 | -313.51 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 948 · loops: 1563910 · loops over 5s: 99 (0.01%)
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
