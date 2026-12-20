---
polybot_auto: true
updated: 2026-12-20 22:38 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-20 22:09 UTC | 33324 checkpoints logged | 30631 graded | 6770 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6722 settled rounds observed · 897 alerts (878 delivered) · **230 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 142/6420 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 655
2. **Model vs market accuracy (Brier, lower is better):** model 0.1538 vs market 0.1573 on 6722 rounds -> model sharper
3. **Simulated profit after fees:** -214.99 on 230 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.48 to +0.62
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 230 trades at the live 0.11 coefficient -234.79 · zero fee -89.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 435/878 · 10s 388/878 · 20s 325/878 · 30s 230/878
5. **Max drawdown:** -272.47
6. **Loop health and missing data:** 644 runs, stalls over 5s 65/1062418 loops, longest BTC price gap 1162.7s · checks with no market quote 2565/33052 (book fallback used 11410) · bad close samples 149 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 230/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 230/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 540/876 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 230 tickets at every delay (right 97/230): 5s -308.85 · 10s -314.49 · 20s -300.63 · 30s -214.99. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 205, of which right 141/205. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5643 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5598 | 65.9% | 65.5% | +0.003 | -0.009 to +0.015 | $+192.28 | NO EDGE |
| Lean (bet the side BTC is on now) | 5606 | 67.9% | 67.7% | +0.002 | -0.010 to +0.014 | $+98.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2774 | 44.4% | 38.1% | +0.063 | +0.046 to +0.079 | $+1736.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1075 | 63.3% | 50.6% | +0.128 | +0.100 to +0.156 | $+1374.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2094 -> **model is sharper**

## 3:30 left (5979 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5919 | 65.9% | 64.5% | +0.014 | +0.003 to +0.025 | $+820.76 | PASSES |
| Lean (bet the side BTC is on now) | 5932 | 72.7% | 71.9% | +0.008 | -0.003 to +0.019 | $+470.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3390 | 37.5% | 32.8% | +0.047 | +0.033 to +0.061 | $+1601.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 650 | 63.7% | 51.1% | +0.126 | +0.090 to +0.162 | $+816.10 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1882 -> **model is sharper**

## 3:00 left (6092 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6005 | 66.1% | 63.7% | +0.024 | +0.014 to +0.035 | $+1456.36 | PASSES |
| Lean (bet the side BTC is on now) | 6019 | 75.8% | 75.3% | +0.005 | -0.006 to +0.015 | $+273.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3816 | 31.7% | 27.9% | +0.037 | +0.025 to +0.050 | $+1423.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 218 | 84.4% | 72.2% | +0.122 | +0.073 to +0.171 | $+265.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (6493 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6068 | 62.0% | 59.5% | +0.025 | +0.016 to +0.034 | $+1529.11 | PASSES |
| Lean (bet the side BTC is on now) | 5983 | 82.3% | 80.0% | +0.023 | +0.013 to +0.032 | $+1348.71 | PASSES |
| Edge (model beats the ask by 3c+) | 4856 | 21.7% | 19.7% | +0.021 | +0.011 to +0.030 | $+997.65 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 184 | 91.3% | 72.5% | +0.188 | +0.146 to +0.229 | $+345.14 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1283 vs market 0.1286 -> **model is sharper**

## 1:00 left (6424 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4811 | 49.6% | 46.6% | +0.030 | +0.021 to +0.039 | $+1447.36 | PASSES |
| Lean (bet the side BTC is on now) | 4014 | 86.7% | 81.7% | +0.050 | +0.040 to +0.060 | $+2013.34 | PASSES |
| Edge (model beats the ask by 3c+) | 5651 | 14.8% | 11.9% | +0.029 | +0.023 to +0.036 | $+1658.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0825 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6736, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=6734, bias $-1.48, sd $35.46 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7435 | 3817 | 55% | 57% |
| 60%-70% | 6819 | 4147 | 65% | 70% |
| 70%-80% | 5435 | 3707 | 75% | 83% |
| 80%-90% | 10931 | 5024 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6722 | 30451 | 0.1538 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6770 (6722 with decision logging, v16+)
- Markets with a signal: 1944
- Alerts attempted: 897 · delivered: 878 · delivery failed: 19
- Simulated fills (quote available, size not verified): 230
- Expired alerts: 648 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 791 markets, would have won 545, +766.82 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 350 markets, would have won 279, +932.48 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 37 markets, would have won 27, +37.01 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 827/878 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7075 · valid comparisons: 6420
- Missing/untrusted: 149 sampling gaps (>6s hole or <20 samples), 468 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.83, typical gap $16.84, worst $559.71
- Coinbase would have named the wrong winner: 142/6420 (2.2%)
- Rounds settling within $10 of the target: 756, wrong winner 131 (17%)
- Rounds settling within $25 of the target: 1851, wrong winner 138 (7%)
- Rounds settling within $50 of the target: 3238, wrong winner 138 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 876 (goal: 300)
- Simulated paper trades: 230 · no-trade (expired/unconfirmed): 646
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 97/230 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -214.99 at $10 a trade · max drawdown: -272.47

## Ticket speed (measured, not assumed)

- Tickets: 897
- Coinbase trade -> we received it: median 994 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 23 ms (worst 184)
- Price read -> decision made: median 67 ms (worst 385)
- Decision -> Discord accepted: median 1620 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 435/876 | 441 | 0 | +530.98 |
| 10s | 388/876 | 488 | 0 | +415.88 |
| 20s | 325/876 | 551 | 0 | +120.00 |
| 30s | 230/876 | 646 | 0 | -214.99 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 644 · loops: 1062418 · loops over 5s: 65 (0.01%)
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
