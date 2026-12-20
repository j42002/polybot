---
polybot_auto: true
updated: 2026-12-20 21:13 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-20 21:12 UTC | 33270 checkpoints logged | 30594 graded | 6761 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6713 settled rounds observed · 895 alerts (876 delivered) · **230 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 141/6411 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 653
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6713 rounds -> model sharper
3. **Simulated profit after fees:** -214.99 on 230 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 230 trades at the live 0.11 coefficient -234.79 · zero fee -89.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 435/876 · 10s 388/876 · 20s 325/876 · 30s 230/876
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 643 runs, stalls over 5s 65/1060768 loops, longest BTC price gap 1162.7s · checks with no market quote 2561/32998 (book fallback used 11389) · bad close samples 149 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 230/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 230/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 539/875 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 230 tickets at every delay (right 97/230): 5s -308.85 · 10s -314.49 · 20s -300.63 · 30s -214.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5636 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5591 | 65.9% | 65.5% | +0.003 | -0.008 to +0.015 | $+195.53 | NO EDGE |
| Lean (bet the side BTC is on now) | 5599 | 67.9% | 67.7% | +0.002 | -0.010 to +0.014 | $+99.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2770 | 44.3% | 38.1% | +0.062 | +0.046 to +0.079 | $+1723.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1074 | 63.3% | 50.6% | +0.127 | +0.099 to +0.156 | $+1368.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2093 -> **model is sharper**

## 3:30 left (5972 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5912 | 65.9% | 64.5% | +0.013 | +0.002 to +0.024 | $+795.94 | PASSES |
| Lean (bet the side BTC is on now) | 5925 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+458.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3386 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1594.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 649 | 63.6% | 51.1% | +0.125 | +0.089 to +0.161 | $+811.13 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1882 -> **model is sharper**

## 3:00 left (6085 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5998 | 66.1% | 63.7% | +0.024 | +0.014 to +0.034 | $+1446.09 | PASSES |
| Lean (bet the side BTC is on now) | 6012 | 75.8% | 75.3% | +0.004 | -0.006 to +0.015 | $+262.17 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3812 | 31.7% | 27.9% | +0.037 | +0.025 to +0.050 | $+1424.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 218 | 84.4% | 72.2% | +0.122 | +0.073 to +0.171 | $+265.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (6485 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6060 | 62.0% | 59.5% | +0.026 | +0.017 to +0.035 | $+1550.79 | PASSES |
| Lean (bet the side BTC is on now) | 5975 | 82.3% | 80.0% | +0.023 | +0.013 to +0.032 | $+1344.56 | PASSES |
| Edge (model beats the ask by 3c+) | 4849 | 21.8% | 19.7% | +0.021 | +0.011 to +0.030 | $+1000.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 184 | 91.3% | 72.5% | +0.188 | +0.146 to +0.229 | $+345.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1286 -> **model is sharper**

## 1:00 left (6416 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4803 | 49.6% | 46.6% | +0.030 | +0.021 to +0.039 | $+1438.02 | PASSES |
| Lean (bet the side BTC is on now) | 4007 | 86.6% | 81.7% | +0.050 | +0.039 to +0.060 | $+1991.78 | PASSES |
| Edge (model beats the ask by 3c+) | 5645 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1648.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6727, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6725, bias $-1.48, sd $35.48 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7416 | 3810 | 55% | 57% |
| 60%-70% | 6811 | 4142 | 65% | 70% |
| 70%-80% | 5434 | 3706 | 75% | 83% |
| 80%-90% | 10922 | 5020 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6713 | 30414 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6761 (6713 with decision logging, v16+)
- Markets with a signal: 1942
- Alerts attempted: 895 · delivered: 876 · delivery failed: 19
- Simulated fills (quote available, size not verified): 230
- Expired alerts: 646 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 790 markets, would have won 544, +761.15 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 350 markets, would have won 279, +932.48 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 825/876 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7064 · valid comparisons: 6411
- Missing/untrusted: 149 sampling gaps (>6s hole or <20 samples), 466 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.83, typical gap $16.85, worst $559.71
- Coinbase would have named the wrong winner: 141/6411 (2.2%)
- Rounds settling within $10 of the target: 754, wrong winner 130 (17%)
- Rounds settling within $25 of the target: 1847, wrong winner 137 (7%)
- Rounds settling within $50 of the target: 3231, wrong winner 137 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 875 (goal: 300)
- Simulated paper trades: 230 · no-trade (expired/unconfirmed): 645
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 97/230 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -214.99 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 895
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 435/875 | 440 | 0 | +530.98 |
| 10s | 388/875 | 487 | 0 | +415.88 |
| 20s | 325/875 | 550 | 0 | +120.00 |
| 30s | 230/875 | 645 | 0 | -214.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 643 · loops: 1060768 · loops over 5s: 65 (0.01%)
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
