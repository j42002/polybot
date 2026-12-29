---
polybot_auto: true
updated: 2026-12-29 07:39 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-29 07:14 UTC | 44071 checkpoints logged | 39212 graded | 8949 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8901 settled rounds observed · 1166 alerts (1135 delivered) · **290 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 175/8499 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 883
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8901 rounds -> model sharper
3. **Simulated profit after fees:** -329.49 on 290 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.51 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 290 trades at the live 0.11 coefficient -354.21 · zero fee -173.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 580/1135 · 10s 507/1135 · 20s 395/1135 · 30s 290/1135
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 854 runs, stalls over 5s 90/1408842 loops, longest BTC price gap 1162.7s · checks with no market quote 4747/43799 (book fallback used 14322) · bad close samples 189 · undelivered alerts 31 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 290/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 290/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 694/1133 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 290 tickets at every delay (right 120/290): 5s -427.90 · 10s -434.52 · 20s -417.15 · 30s -329.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 289, of which right 197/289. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7008 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6960 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+425.81 | NO EDGE |
| Lean (bet the side BTC is on now) | 6971 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+223.45 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3428 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2217.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1361 | 63.9% | 50.8% | +0.131 | +0.106 to +0.156 | $+1788.99 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2098 -> **model is sharper**

## 3:30 left (7480 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7417 | 65.9% | 64.3% | +0.016 | +0.007 to +0.026 | $+1215.29 | PASSES |
| Lean (bet the side BTC is on now) | 7432 | 72.4% | 71.7% | +0.007 | -0.003 to +0.017 | $+542.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4205 | 38.3% | 33.3% | +0.049 | +0.037 to +0.062 | $+2081.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 847 | 62.8% | 50.8% | +0.120 | +0.088 to +0.151 | $+1013.15 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7702 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7605 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1996.61 | PASSES |
| Lean (bet the side BTC is on now) | 7621 | 75.8% | 74.9% | +0.008 | -0.001 to +0.017 | $+613.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4739 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1808.81 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 274 | 85.8% | 72.2% | +0.136 | +0.095 to +0.177 | $+372.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8512 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7992 | 61.7% | 59.3% | +0.024 | +0.016 to +0.032 | $+1885.89 | PASSES |
| Lean (bet the side BTC is on now) | 7880 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1583.31 | PASSES |
| Edge (model beats the ask by 3c+) | 6334 | 22.5% | 20.1% | +0.024 | +0.016 to +0.033 | $+1537.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 252 | 90.1% | 72.1% | +0.179 | +0.142 to +0.217 | $+451.83 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1313 -> **model is sharper**

## 1:00 left (8510 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6451 | 50.4% | 47.2% | +0.032 | +0.024 to +0.039 | $+2053.49 | PASSES |
| Lean (bet the side BTC is on now) | 5408 | 86.6% | 81.6% | +0.050 | +0.041 to +0.059 | $+2707.36 | PASSES |
| Edge (model beats the ask by 3c+) | 7497 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+2027.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8915, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=8913, bias $-1.35, sd $31.97 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9560 | 4919 | 55% | 57% |
| 60%-70% | 8677 | 5333 | 65% | 71% |
| 70%-80% | 6945 | 4786 | 75% | 83% |
| 80%-90% | 14019 | 6559 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8901 | 39032 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8949 (8901 with decision logging, v16+)
- Markets with a signal: 2503
- Alerts attempted: 1166 · delivered: 1135 · delivery failed: 31
- Simulated fills (quote available, size not verified): 290
- Expired alerts: 845 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1003 markets, would have won 696, +990.96 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 440 markets, would have won 353, +1188.97 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 58 markets, would have won 48, +109.14 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1080/1135 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9382 · valid comparisons: 8499
- Missing/untrusted: 189 sampling gaps (>6s hole or <20 samples), 656 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.62, typical gap $14.71, worst $559.71
- Coinbase would have named the wrong winner: 175/8499 (2.1%)
- Rounds settling within $10 of the target: 1093, wrong winner 164 (15%)
- Rounds settling within $25 of the target: 2629, wrong winner 171 (7%)
- Rounds settling within $50 of the target: 4529, wrong winner 171 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1133 (goal: 300)
- Simulated paper trades: 290 · no-trade (expired/unconfirmed): 843
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 120/290 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -329.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1166
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 579/1133 | 554 | 0 | +678.66 |
| 10s | 506/1133 | 627 | 0 | +485.30 |
| 20s | 395/1133 | 738 | 0 | +11.24 |
| 30s | 290/1133 | 843 | 0 | -329.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 854 · loops: 1408842 · loops over 5s: 90 (0.01%)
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
