---
polybot_auto: true
updated: 2026-12-23 14:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 14:26 UTC | 36769 checkpoints logged | 33538 graded | 7471 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7423 settled rounds observed · 989 alerts (970 delivered) · **253 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7088 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 724
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 7423 rounds -> model sharper
3. **Simulated profit after fees:** -289.88 on 253 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.61 to +0.32
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 253 trades at the live 0.11 coefficient -311.58 · zero fee -152.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 485/970 · 10s 422/970 · 20s 350/970 · 30s 253/970
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 711 runs, stalls over 5s 67/1172961 loops, longest BTC price gap 1162.7s · checks with no market quote 3117/36497 (book fallback used 12477) · bad close samples 163 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 253/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 253/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 595/969 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 253 tickets at every delay (right 105/253): 5s -389.93 · 10s -396.33 · 20s -377.83 · 30s -289.88. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 232, of which right 158/232. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6127 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6081 | 65.9% | 65.4% | +0.005 | -0.006 to +0.017 | $+328.78 | NO EDGE |
| Lean (bet the side BTC is on now) | 6090 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+198.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3004 | 45.1% | 38.4% | +0.067 | +0.051 to +0.083 | $+2013.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1186 | 63.7% | 50.7% | +0.130 | +0.104 to +0.157 | $+1546.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2098 -> **model is sharper**

## 3:30 left (6500 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6439 | 65.8% | 64.3% | +0.015 | +0.005 to +0.026 | $+980.29 | PASSES |
| Lean (bet the side BTC is on now) | 6452 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+463.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3676 | 37.8% | 33.0% | +0.048 | +0.035 to +0.062 | $+1782.61 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 710 | 63.1% | 50.9% | +0.122 | +0.087 to +0.156 | $+863.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1885 -> **model is sharper**

## 3:00 left (6649 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6559 | 66.2% | 63.6% | +0.026 | +0.016 to +0.036 | $+1715.53 | PASSES |
| Lean (bet the side BTC is on now) | 6575 | 75.8% | 75.1% | +0.006 | -0.003 to +0.016 | $+425.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4130 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1583.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 241 | 85.1% | 72.3% | +0.128 | +0.082 to +0.173 | $+307.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7168 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6714 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1738.00 | PASSES |
| Lean (bet the side BTC is on now) | 6623 | 82.2% | 79.9% | +0.023 | +0.014 to +0.032 | $+1534.30 | PASSES |
| Edge (model beats the ask by 3c+) | 5351 | 22.0% | 19.9% | +0.020 | +0.011 to +0.029 | $+1089.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 206 | 91.3% | 72.5% | +0.188 | +0.148 to +0.227 | $+386.62 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1294 -> **model is sharper**

## 1:00 left (7094 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5341 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1653.45 | PASSES |
| Lean (bet the side BTC is on now) | 4467 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2285.69 | PASSES |
| Edge (model beats the ask by 3c+) | 6231 | 14.9% | 12.0% | +0.029 | +0.023 to +0.036 | $+1824.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7437, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7435, bias $-1.46, sd $34.20 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8171 | 4187 | 55% | 57% |
| 60%-70% | 7447 | 4561 | 65% | 71% |
| 70%-80% | 5959 | 4076 | 75% | 83% |
| 80%-90% | 11950 | 5520 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7423 | 33358 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7471 (7423 with decision logging, v16+)
- Markets with a signal: 2145
- Alerts attempted: 989 · delivered: 970 · delivery failed: 19
- Simulated fills (quote available, size not verified): 253
- Expired alerts: 717 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 870 markets, would have won 601, +834.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 383 markets, would have won 308, +1048.83 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 45 markets, would have won 35, +65.05 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 918/970 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7812 · valid comparisons: 7088
- Missing/untrusted: 163 sampling gaps (>6s hole or <20 samples), 523 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $16.04, worst $559.71
- Coinbase would have named the wrong winner: 149/7088 (2.1%)
- Rounds settling within $10 of the target: 846, wrong winner 138 (16%)
- Rounds settling within $25 of the target: 2081, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3634, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 969 (goal: 300)
- Simulated paper trades: 253 · no-trade (expired/unconfirmed): 716
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/253 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -289.88 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 989
- Coinbase trade -> we received it: median 1001 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 485/969 | 484 | 0 | +510.85 |
| 10s | 422/969 | 547 | 0 | +364.34 |
| 20s | 350/969 | 619 | 0 | +39.98 |
| 30s | 253/969 | 716 | 0 | -289.88 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 711 · loops: 1172961 · loops over 5s: 67 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
