---
polybot_auto: true
updated: 2026-12-24 22:48 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-24 22:48 UTC | 38436 checkpoints logged | 35049 graded | 7810 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7762 settled rounds observed · 1060 alerts (1036 delivered) · **265 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 154/7412 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 774
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7762 rounds -> model sharper
3. **Simulated profit after fees:** -271.09 on 265 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.46 to +0.41
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 265 trades at the live 0.11 coefficient -293.78 · zero fee -127.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 512/1036 · 10s 446/1036 · 20s 362/1036 · 30s 265/1036
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 745 runs, stalls over 5s 78/1229030 loops, longest BTC price gap 1162.7s · checks with no market quote 3277/38164 (book fallback used 13190) · bad close samples 169 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 265/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 265/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 636/1034 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 265 tickets at every delay (right 111/265): 5s -362.52 · 10s -368.92 · 20s -359.04 · 30s -271.09. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 247, of which right 168/247. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6399 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6353 | 66.0% | 65.4% | +0.006 | -0.005 to +0.017 | $+396.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 6362 | 67.9% | 67.6% | +0.003 | -0.008 to +0.015 | $+212.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3148 | 44.9% | 38.4% | +0.065 | +0.050 to +0.081 | $+2050.27 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1249 | 63.7% | 50.7% | +0.131 | +0.105 to +0.157 | $+1632.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6791 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6730 | 66.0% | 64.3% | +0.017 | +0.007 to +0.028 | $+1156.16 | PASSES |
| Lean (bet the side BTC is on now) | 6743 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+538.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3848 | 38.1% | 33.1% | +0.050 | +0.037 to +0.064 | $+1937.30 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 752 | 63.2% | 50.8% | +0.123 | +0.090 to +0.157 | $+928.02 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (6953 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6861 | 66.2% | 63.5% | +0.027 | +0.017 to +0.037 | $+1854.54 | PASSES |
| Lean (bet the side BTC is on now) | 6877 | 75.8% | 75.1% | +0.007 | -0.003 to +0.017 | $+479.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4312 | 32.1% | 28.3% | +0.039 | +0.027 to +0.050 | $+1667.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 250 | 85.6% | 72.2% | +0.134 | +0.090 to +0.178 | $+335.35 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1680 -> **model is sharper**

## 2:00 left (7490 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7023 | 62.1% | 59.5% | +0.026 | +0.017 to +0.034 | $+1813.19 | PASSES |
| Lean (bet the side BTC is on now) | 6926 | 82.3% | 79.9% | +0.024 | +0.015 to +0.033 | $+1661.61 | PASSES |
| Edge (model beats the ask by 3c+) | 5583 | 22.1% | 19.9% | +0.021 | +0.013 to +0.030 | $+1188.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 91.1% | 72.4% | +0.186 | +0.147 to +0.226 | $+397.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1295 -> **model is sharper**

## 1:00 left (7416 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5583 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1700.13 | PASSES |
| Lean (bet the side BTC is on now) | 4666 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2330.56 | PASSES |
| Edge (model beats the ask by 3c+) | 6523 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1893.05 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7776, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7774, bias $-1.49, sd $33.69 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8560 | 4382 | 55% | 57% |
| 60%-70% | 7779 | 4762 | 65% | 71% |
| 70%-80% | 6202 | 4242 | 75% | 83% |
| 80%-90% | 12497 | 5772 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7762 | 34869 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7810 (7762 with decision logging, v16+)
- Markets with a signal: 2257
- Alerts attempted: 1060 · delivered: 1036 · delivery failed: 24
- Simulated fills (quote available, size not verified): 265
- Expired alerts: 771 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 902 markets, would have won 623, +869.45 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 398 markets, would have won 319, +1085.19 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 48 markets, would have won 38, +74.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 983/1036 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8186 · valid comparisons: 7412
- Missing/untrusted: 169 sampling gaps (>6s hole or <20 samples), 567 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $15.70, worst $559.71
- Coinbase would have named the wrong winner: 154/7412 (2.1%)
- Rounds settling within $10 of the target: 877, wrong winner 143 (16%)
- Rounds settling within $25 of the target: 2182, wrong winner 150 (7%)
- Rounds settling within $50 of the target: 3814, wrong winner 150 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1034 (goal: 300)
- Simulated paper trades: 265 · no-trade (expired/unconfirmed): 769
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 111/265 = 42% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -271.09 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1060
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 512/1034 | 522 | 0 | +600.20 |
| 10s | 446/1034 | 588 | 0 | +444.09 |
| 20s | 362/1034 | 672 | 0 | +58.77 |
| 30s | 265/1034 | 769 | 0 | -271.09 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 745 · loops: 1229030 · loops over 5s: 78 (0.01%)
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
