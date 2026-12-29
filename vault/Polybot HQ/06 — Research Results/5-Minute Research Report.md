---
polybot_auto: true
updated: 2026-12-29 17:31 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-29 16:46 UTC | 44591 checkpoints logged | 39588 graded | 9055 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9007 settled rounds observed · 1175 alerts (1143 delivered) · **294 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 177/8600 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 892
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 9007 rounds -> model sharper
3. **Simulated profit after fees:** -324.49 on 294 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.47 to +0.26
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 294 trades at the live 0.11 coefficient -349.54 · zero fee -166.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 586/1143 · 10s 513/1143 · 20s 400/1143 · 30s 295/1143
5. **Max drawdown:** -390.57
6. **Loop health and missing data:** 864 runs, stalls over 5s 92/1425337 loops, longest BTC price gap 1162.7s · checks with no market quote 4889/44319 (book fallback used 14444) · bad close samples 191 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 294/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 294/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 698/1141 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 294 tickets at every delay (right 122/294): 5s -423.38 · 10s -430.00 · 20s -412.15 · 30s -324.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 291, of which right 198/291. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7062 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7014 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+405.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 7025 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+228.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3459 | 45.1% | 38.6% | +0.064 | +0.050 to +0.079 | $+2230.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1371 | 64.0% | 50.8% | +0.133 | +0.108 to +0.158 | $+1820.34 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7543 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7480 | 65.9% | 64.3% | +0.016 | +0.007 to +0.026 | $+1225.19 | PASSES |
| Lean (bet the side BTC is on now) | 7495 | 72.4% | 71.7% | +0.007 | -0.003 to +0.017 | $+542.92 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4238 | 38.3% | 33.4% | +0.050 | +0.037 to +0.062 | $+2098.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 854 | 62.8% | 50.9% | +0.119 | +0.087 to +0.150 | $+1013.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1889 -> **model is sharper**

## 3:00 left (7771 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7674 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1977.00 | PASSES |
| Lean (bet the side BTC is on now) | 7690 | 75.7% | 74.9% | +0.008 | -0.002 to +0.017 | $+580.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4778 | 32.3% | 28.4% | +0.039 | +0.027 to +0.050 | $+1840.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1684 -> **model is sharper**

## 2:00 left (8601 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8075 | 61.7% | 59.3% | +0.024 | +0.016 to +0.032 | $+1914.74 | PASSES |
| Lean (bet the side BTC is on now) | 7961 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1626.57 | PASSES |
| Edge (model beats the ask by 3c+) | 6408 | 22.5% | 20.1% | +0.024 | +0.016 to +0.033 | $+1558.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 90.2% | 72.1% | +0.181 | +0.144 to +0.218 | $+462.47 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1313 -> **model is sharper**

## 1:00 left (8611 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6523 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2067.08 | PASSES |
| Lean (bet the side BTC is on now) | 5467 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2745.21 | PASSES |
| Edge (model beats the ask by 3c+) | 7584 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2071.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9021, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9019, bias $-1.39, sd $31.83 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9644 | 4963 | 55% | 57% |
| 60%-70% | 8749 | 5380 | 65% | 71% |
| 70%-80% | 7016 | 4834 | 75% | 83% |
| 80%-90% | 14168 | 6632 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9007 | 39408 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9055 (9007 with decision logging, v16+)
- Markets with a signal: 2525
- Alerts attempted: 1175 · delivered: 1143 · delivery failed: 32
- Simulated fills (quote available, size not verified): 295
- Expired alerts: 848 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1009 markets, would have won 702, +1012.73 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1088/1143 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9492 · valid comparisons: 8600
- Missing/untrusted: 191 sampling gaps (>6s hole or <20 samples), 663 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.63, worst $559.71
- Coinbase would have named the wrong winner: 177/8600 (2.1%)
- Rounds settling within $10 of the target: 1105, wrong winner 166 (15%)
- Rounds settling within $25 of the target: 2658, wrong winner 173 (7%)
- Rounds settling within $50 of the target: 4581, wrong winner 173 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1141 (goal: 300)
- Simulated paper trades: 294 · no-trade (expired/unconfirmed): 847
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 122/294 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -324.49 at $10 a trade · max drawdown: -390.57

## Ticket speed (measured, not assumed)

- Tickets: 1175
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 585/1141 | 556 | 0 | +685.83 |
| 10s | 512/1141 | 629 | 0 | +492.47 |
| 20s | 399/1141 | 742 | 0 | +16.24 |
| 30s | 294/1141 | 847 | 0 | -324.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 864 · loops: 1425337 · loops over 5s: 92 (0.01%)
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
