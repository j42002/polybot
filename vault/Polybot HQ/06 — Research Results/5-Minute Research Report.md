---
polybot_auto: true
updated: 2026-12-24 14:33 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-24 14:14 UTC | 37967 checkpoints logged | 34582 graded | 7713 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7665 settled rounds observed · 1033 alerts (1011 delivered) · **260 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7321 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 766
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7665 rounds -> model sharper
3. **Simulated profit after fees:** -312.42 on 260 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.65 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 260 trades at the live 0.11 coefficient -334.69 · zero fee -171.60. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 499/1011 · 10s 434/1011 · 20s 357/1011 · 30s 260/1011
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 736 runs, stalls over 5s 72/1214194 loops, longest BTC price gap 1162.7s · checks with no market quote 3273/37695 (book fallback used 12979) · bad close samples 167 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 260/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 260/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 618/1010 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 260 tickets at every delay (right 107/260): 5s -407.26 · 10s -413.66 · 20s -400.37 · 30s -312.42. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 239, of which right 162/239. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6307 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6261 | 66.0% | 65.4% | +0.006 | -0.005 to +0.018 | $+400.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 6270 | 67.8% | 67.6% | +0.003 | -0.009 to +0.014 | $+174.83 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3098 | 44.9% | 38.5% | +0.064 | +0.049 to +0.080 | $+1995.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1229 | 63.5% | 50.7% | +0.129 | +0.102 to +0.155 | $+1579.62 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2097 -> **model is sharper**

## 3:30 left (6695 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6634 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1125.80 | PASSES |
| Lean (bet the side BTC is on now) | 6647 | 72.6% | 71.8% | +0.008 | -0.002 to +0.019 | $+551.99 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3781 | 38.2% | 33.1% | +0.051 | +0.037 to +0.064 | $+1926.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 736 | 63.2% | 50.9% | +0.123 | +0.089 to +0.157 | $+905.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1889 -> **model is sharper**

## 3:00 left (6858 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6766 | 66.3% | 63.6% | +0.027 | +0.017 to +0.037 | $+1815.67 | PASSES |
| Lean (bet the side BTC is on now) | 6782 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+439.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4250 | 32.1% | 28.3% | +0.038 | +0.027 to +0.050 | $+1629.21 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 249 | 85.5% | 72.2% | +0.134 | +0.090 to +0.178 | $+332.75 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1681 -> **model is sharper**

## 2:00 left (7397 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6936 | 62.0% | 59.4% | +0.025 | +0.017 to +0.034 | $+1766.34 | PASSES |
| Lean (bet the side BTC is on now) | 6842 | 82.3% | 79.8% | +0.024 | +0.016 to +0.033 | $+1650.50 | PASSES |
| Edge (model beats the ask by 3c+) | 5514 | 22.0% | 20.0% | +0.020 | +0.012 to +0.029 | $+1120.95 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 212 | 91.0% | 72.5% | +0.186 | +0.146 to +0.225 | $+393.73 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1293 -> **model is sharper**

## 1:00 left (7325 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5515 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1664.63 | PASSES |
| Lean (bet the side BTC is on now) | 4617 | 86.7% | 81.7% | +0.050 | +0.040 to +0.060 | $+2310.67 | PASSES |
| Edge (model beats the ask by 3c+) | 6442 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1853.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7679, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7677, bias $-1.51, sd $33.78 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8443 | 4328 | 55% | 57% |
| 60%-70% | 7679 | 4700 | 65% | 71% |
| 70%-80% | 6127 | 4191 | 75% | 83% |
| 80%-90% | 12322 | 5697 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7665 | 34402 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7713 (7665 with decision logging, v16+)
- Markets with a signal: 2220
- Alerts attempted: 1033 · delivered: 1011 · delivery failed: 22
- Simulated fills (quote available, size not verified): 260
- Expired alerts: 751 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 897 markets, would have won 620, +867.46 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 392 markets, would have won 315, +1071.67 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 47 markets, would have won 37, +71.42 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 958/1011 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8087 · valid comparisons: 7321
- Missing/untrusted: 167 sampling gaps (>6s hole or <20 samples), 561 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.79, worst $559.71
- Coinbase would have named the wrong winner: 154/7321 (2.1%)
- Rounds settling within $10 of the target: 869, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2163, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3779, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1010 (goal: 300)
- Simulated paper trades: 260 · no-trade (expired/unconfirmed): 750
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 107/260 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -312.42 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1033
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1619 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 499/1010 | 511 | 0 | +508.42 |
| 10s | 434/1010 | 576 | 0 | +359.75 |
| 20s | 357/1010 | 653 | 0 | +17.44 |
| 30s | 260/1010 | 750 | 0 | -312.42 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 736 · loops: 1214194 · loops over 5s: 72 (0.01%)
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
