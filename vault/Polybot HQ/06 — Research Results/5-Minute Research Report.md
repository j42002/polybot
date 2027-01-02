---
polybot_auto: true
updated: 2027-01-02 14:58 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2027-01-02 14:07 UTC | 49662 checkpoints logged | 43413 graded | 10079 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 10031 settled rounds observed · 1295 alerts (1257 delivered) · **333 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 201/9585 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 984
2. **Model vs market accuracy (Brier, lower is better):** model 0.1532 vs market 0.1565 on 10031 rounds -> model sharper
3. **Simulated profit after fees:** -287.10 on 333 trades of $10 · win rate 43% vs break-even 46%, 95% range per trade -2.14 to +0.42
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 333 trades at the live 0.11 coefficient -315.44 · zero fee -107.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 663/1257 · 10s 579/1257 · 20s 440/1257 · 30s 333/1257
5. **Max drawdown:** -447.03
6. **Loop health and missing data:** 962 runs, stalls over 5s 100/1587006 loops, longest BTC price gap 1162.7s · checks with no market quote 6135/49390 (book fallback used 15394) · bad close samples 206 · undelivered alerts 38 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 333/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 333/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 768/1256 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 333 tickets at every delay (right 142/333): 5s -375.22 · 10s -385.06 · 20s -379.03 · 30s -287.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 330, of which right 222/330. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7642 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7594 | 66.0% | 65.3% | +0.007 | -0.003 to +0.018 | $+560.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 7605 | 68.1% | 67.5% | +0.005 | -0.005 to +0.016 | $+411.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3745 | 45.2% | 38.6% | +0.065 | +0.051 to +0.080 | $+2452.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1496 | 64.0% | 50.7% | +0.133 | +0.109 to +0.157 | $+1990.76 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2093 -> **model is sharper**

## 3:30 left (8188 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8123 | 65.8% | 64.2% | +0.016 | +0.007 to +0.025 | $+1295.42 | PASSES |
| Lean (bet the side BTC is on now) | 8139 | 72.6% | 71.7% | +0.009 | +0.000 to +0.019 | $+769.83 | PASSES |
| Edge (model beats the ask by 3c+) | 4601 | 38.2% | 33.3% | +0.048 | +0.036 to +0.060 | $+2220.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 926 | 62.7% | 50.9% | +0.119 | +0.088 to +0.149 | $+1099.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1885 -> **model is sharper**

## 3:00 left (8454 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8353 | 65.9% | 63.5% | +0.023 | +0.015 to +0.032 | $+1955.23 | PASSES |
| Lean (bet the side BTC is on now) | 8368 | 75.8% | 74.9% | +0.009 | -0.000 to +0.018 | $+732.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5218 | 32.2% | 28.4% | +0.038 | +0.027 to +0.048 | $+1967.04 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 293 | 85.7% | 72.2% | +0.135 | +0.095 to +0.175 | $+395.24 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1683 -> **model is sharper**

## 2:00 left (9537 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8948 | 61.6% | 59.2% | +0.024 | +0.017 to +0.032 | $+2150.09 | PASSES |
| Lean (bet the side BTC is on now) | 8821 | 81.5% | 79.5% | +0.020 | +0.012 to +0.027 | $+1743.76 | PASSES |
| Edge (model beats the ask by 3c+) | 7160 | 22.5% | 20.2% | +0.023 | +0.015 to +0.031 | $+1652.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 283 | 90.1% | 72.1% | +0.180 | +0.144 to +0.215 | $+508.18 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1310 vs market 0.1311 -> **model is sharper**

## 1:00 left (9592 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7268 | 50.5% | 47.3% | +0.031 | +0.024 to +0.038 | $+2278.50 | PASSES |
| Lean (bet the side BTC is on now) | 6101 | 86.4% | 81.3% | +0.051 | +0.043 to +0.060 | $+3123.94 | PASSES |
| Edge (model beats the ask by 3c+) | 8466 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2288.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0849 vs market 0.0900 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=10045, bias $-0.00, sd $0.16 (set BASIS_SD near 0)
- spot at open: n=10043, bias $-1.53, sd $30.77 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10562 | 5460 | 55% | 57% |
| 60%-70% | 9558 | 5878 | 65% | 71% |
| 70%-80% | 7732 | 5334 | 75% | 83% |
| 80%-90% | 15550 | 7344 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 10031 | 43233 | 0.1532 | 0.1565 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 10079 (10031 with decision logging, v16+)
- Markets with a signal: 2752
- Alerts attempted: 1295 · delivered: 1257 · delivery failed: 38
- Simulated fills (quote available, size not verified): 333
- Expired alerts: 924 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1096 markets, would have won 765, +1114.38 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 474 markets, would have won 379, +1274.82 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 10 markets, would have won 5, -3.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 61 markets, would have won 51, +119.29 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1199/1257 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10569 · valid comparisons: 9585
- Missing/untrusted: 206 sampling gaps (>6s hole or <20 samples), 740 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.71, typical gap $13.94, worst $559.71
- Coinbase would have named the wrong winner: 201/9585 (2.1%)
- Rounds settling within $10 of the target: 1276, wrong winner 186 (15%)
- Rounds settling within $25 of the target: 3044, wrong winner 197 (6%)
- Rounds settling within $50 of the target: 5224, wrong winner 197 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1256 (goal: 300)
- Simulated paper trades: 333 · no-trade (expired/unconfirmed): 923
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 142/333 = 43% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -287.10 at $10 a trade · max drawdown: -447.03

## Ticket speed (measured, not assumed)

- Tickets: 1295
- Coinbase trade -> we received it: median 1013 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 614)
- Decision -> Discord accepted: median 1612 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 663/1256 | 593 | 0 | +809.49 |
| 10s | 579/1256 | 677 | 0 | +584.32 |
| 20s | 440/1256 | 816 | 0 | +68.47 |
| 30s | 333/1256 | 923 | 0 | -287.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 962 · loops: 1587006 · loops over 5s: 100 (0.01%)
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
