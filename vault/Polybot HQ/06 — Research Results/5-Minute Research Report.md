---
polybot_auto: true
updated: 2026-12-25 19:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-25 19:44 UTC | 39587 checkpoints logged | 36188 graded | 8047 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7999 settled rounds observed · 1098 alerts (1073 delivered) · **273 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 157/7635 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 793
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 7999 rounds -> model sharper
3. **Simulated profit after fees:** -279.79 on 273 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.43 to +0.38
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 273 trades at the live 0.11 coefficient -302.99 · zero fee -133.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 537/1073 · 10s 469/1073 · 20s 373/1073 · 30s 273/1073
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 767 runs, stalls over 5s 80/1265325 loops, longest BTC price gap 1162.7s · checks with no market quote 3287/39315 (book fallback used 13731) · bad close samples 174 · undelivered alerts 25 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 273/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 273/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 661/1072 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 273 tickets at every delay (right 115/273): 5s -368.31 · 10s -374.69 · 20s -367.74 · 30s -279.79. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 264, of which right 179/264. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6625 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6579 | 66.0% | 65.3% | +0.007 | -0.004 to +0.018 | $+481.94 | NO EDGE |
| Lean (bet the side BTC is on now) | 6588 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+283.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3259 | 45.4% | 38.7% | +0.067 | +0.052 to +0.082 | $+2183.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1301 | 64.1% | 50.8% | +0.133 | +0.108 to +0.159 | $+1735.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2098 -> **model is sharper**

## 3:30 left (7022 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6961 | 66.1% | 64.3% | +0.017 | +0.007 to +0.027 | $+1192.16 | PASSES |
| Lean (bet the side BTC is on now) | 6974 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+566.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3973 | 38.2% | 33.2% | +0.051 | +0.038 to +0.064 | $+2015.70 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 777 | 63.2% | 50.9% | +0.123 | +0.090 to +0.156 | $+956.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1885 -> **model is sharper**

## 3:00 left (7184 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7091 | 66.1% | 63.5% | +0.026 | +0.016 to +0.035 | $+1839.85 | PASSES |
| Lean (bet the side BTC is on now) | 7107 | 75.7% | 75.1% | +0.006 | -0.003 to +0.016 | $+461.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4431 | 32.2% | 28.3% | +0.040 | +0.028 to +0.051 | $+1755.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1684 -> **model is sharper**

## 2:00 left (7718 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7239 | 62.0% | 59.4% | +0.026 | +0.018 to +0.034 | $+1875.14 | PASSES |
| Lean (bet the side BTC is on now) | 7137 | 82.1% | 79.8% | +0.023 | +0.014 to +0.031 | $+1615.58 | PASSES |
| Edge (model beats the ask by 3c+) | 5750 | 22.1% | 20.0% | +0.022 | +0.013 to +0.030 | $+1252.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 219 | 90.9% | 72.3% | +0.185 | +0.147 to +0.224 | $+406.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1297 -> **model is sharper**

## 1:00 left (7639 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5762 | 50.0% | 47.0% | +0.031 | +0.023 to +0.039 | $+1764.87 | PASSES |
| Lean (bet the side BTC is on now) | 4816 | 86.8% | 81.8% | +0.051 | +0.041 to +0.060 | $+2434.07 | PASSES |
| Edge (model beats the ask by 3c+) | 6716 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1926.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8013, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8011, bias $-1.47, sd $33.35 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8854 | 4531 | 55% | 57% |
| 60%-70% | 8034 | 4917 | 65% | 71% |
| 70%-80% | 6397 | 4374 | 75% | 83% |
| 80%-90% | 12892 | 5955 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7999 | 36008 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8047 (7999 with decision logging, v16+)
- Markets with a signal: 2340
- Alerts attempted: 1098 · delivered: 1073 · delivery failed: 25
- Simulated fills (quote available, size not verified): 273
- Expired alerts: 800 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 931 markets, would have won 643, +903.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 411 markets, would have won 330, +1125.84 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 52 markets, would have won 42, +88.74 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1018/1073 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8428 · valid comparisons: 7635
- Missing/untrusted: 174 sampling gaps (>6s hole or <20 samples), 581 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.48, worst $559.71
- Coinbase would have named the wrong winner: 157/7635 (2.1%)
- Rounds settling within $10 of the target: 903, wrong winner 146 (16%)
- Rounds settling within $25 of the target: 2250, wrong winner 153 (7%)
- Rounds settling within $50 of the target: 3934, wrong winner 153 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1072 (goal: 300)
- Simulated paper trades: 273 · no-trade (expired/unconfirmed): 799
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/273 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -279.79 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1098
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 537/1072 | 535 | 0 | +621.06 |
| 10s | 469/1072 | 603 | 0 | +452.55 |
| 20s | 373/1072 | 699 | 0 | +18.68 |
| 30s | 273/1072 | 799 | 0 | -279.79 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 767 · loops: 1265325 · loops over 5s: 80 (0.01%)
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
