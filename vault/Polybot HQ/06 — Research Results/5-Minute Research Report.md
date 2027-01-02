---
polybot_auto: true
updated: 2027-01-02 15:04 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-02 15:04 UTC | 49715 checkpoints logged | 43468 graded | 10090 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 10042 settled rounds observed · 1297 alerts (1259 delivered) · **333 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 201/9596 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 984
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1566 on 10042 rounds -> model sharper
3. **Simulated profit after fees:** -287.10 on 333 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -2.14 to +0.42
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 333 trades at the live 0.11 coefficient -315.44 · zero fee -107.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 664/1259 · 10s 580/1259 · 20s 440/1259 · 30s 333/1259
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 963 runs, stalls over 5s 100/1588656 loops, longest BTC price gap 1162.7s · checks with no market quote 6135/49443 (book fallback used 15414) · bad close samples 206 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 333/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 333/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 770/1258 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 333 tickets at every delay (right 142/333): 5s -375.22 · 10s -385.06 · 20s -379.03 · 30s -287.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 331, of which right 223/331. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7653 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7605 | 66.0% | 65.3% | +0.007 | -0.003 to +0.018 | $+556.34 | NO EDGE |
| Lean (bet the side BTC is on now) | 7616 | 68.1% | 67.5% | +0.005 | -0.005 to +0.016 | $+407.36 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3751 | 45.2% | 38.6% | +0.065 | +0.051 to +0.080 | $+2452.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1497 | 64.1% | 50.7% | +0.133 | +0.110 to +0.157 | $+1995.82 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2093 -> **model is sharper**

## 3:30 left (8199 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8134 | 65.7% | 64.2% | +0.016 | +0.006 to +0.025 | $+1279.06 | PASSES |
| Lean (bet the side BTC is on now) | 8150 | 72.6% | 71.7% | +0.009 | -0.000 to +0.019 | $+760.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4611 | 38.2% | 33.4% | +0.049 | +0.036 to +0.061 | $+2241.10 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 928 | 62.7% | 50.9% | +0.119 | +0.088 to +0.149 | $+1100.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1886 -> **model is sharper**

## 3:00 left (8465 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8364 | 65.8% | 63.5% | +0.023 | +0.014 to +0.032 | $+1943.00 | PASSES |
| Lean (bet the side BTC is on now) | 8379 | 75.8% | 74.9% | +0.009 | -0.000 to +0.017 | $+730.59 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5226 | 32.2% | 28.4% | +0.038 | +0.027 to +0.048 | $+1973.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1683 -> **model is sharper**

## 2:00 left (9548 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8959 | 61.6% | 59.2% | +0.024 | +0.016 to +0.031 | $+2144.24 | PASSES |
| Lean (bet the side BTC is on now) | 8832 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1730.04 | PASSES |
| Edge (model beats the ask by 3c+) | 7169 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1660.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 283 | 90.1% | 72.1% | +0.180 | +0.144 to +0.215 | $+508.18 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1312 vs market 0.1313 -> **model is sharper**

## 1:00 left (9603 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7277 | 50.5% | 47.3% | +0.031 | +0.024 to +0.039 | $+2289.29 | PASSES |
| Lean (bet the side BTC is on now) | 6110 | 86.4% | 81.3% | +0.051 | +0.043 to +0.060 | $+3127.95 | PASSES |
| Edge (model beats the ask by 3c+) | 8475 | 14.8% | 12.0% | +0.027 | +0.022 to +0.033 | $+2310.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0849 vs market 0.0901 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=10056, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=10054, bias $-1.52, sd $30.76 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10577 | 5468 | 55% | 57% |
| 60%-70% | 9578 | 5888 | 65% | 71% |
| 70%-80% | 7743 | 5341 | 75% | 83% |
| 80%-90% | 15559 | 7350 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 10042 | 43288 | 0.1532 | 0.1566 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 10090 (10042 with decision logging, v16+)
- Markets with a signal: 2755
- Alerts attempted: 1297 · delivered: 1259 · delivery failed: 38
- Simulated fills (quote available, size not verified): 333
- Expired alerts: 926 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1096 markets, would have won 765, +1114.38 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 475 markets, would have won 379, +1271.00 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1201/1259 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10580 · valid comparisons: 9596
- Missing/untrusted: 206 sampling gaps (>6s hole or <20 samples), 740 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.70, typical gap $13.94, worst $559.71
- Coinbase would have named the wrong winner: 201/9596 (2.1%)
- Rounds settling within $10 of the target: 1280, wrong winner 186 (15%)
- Rounds settling within $25 of the target: 3049, wrong winner 197 (6%)
- Rounds settling within $50 of the target: 5232, wrong winner 197 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1258 (goal: 300)
- Simulated paper trades: 333 · no-trade (expired/unconfirmed): 925
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 142/333 = 43% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -287.10 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1297
- Coinbase trade -> we received it: median 1013 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 664/1258 | 594 | 0 | +820.26 |
| 10s | 580/1258 | 678 | 0 | +595.09 |
| 20s | 440/1258 | 818 | 0 | +68.47 |
| 30s | 333/1258 | 925 | 0 | -287.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 963 · loops: 1588656 · loops over 5s: 100 (0.01%)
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
