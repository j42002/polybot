---
polybot_auto: true
updated: 2026-12-24 00:35 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 23:57 UTC | 37291 checkpoints logged | 34005 graded | 7576 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7528 settled rounds observed · 1009 alerts (987 delivered) · **256 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 153/7188 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 734
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 7528 rounds -> model sharper
3. **Simulated profit after fees:** -321.38 on 256 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.71 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 256 trades at the live 0.11 coefficient -343.32 · zero fee -182.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 489/987 · 10s 426/987 · 20s 353/987 · 30s 256/987
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 721 runs, stalls over 5s 71/1189446 loops, longest BTC price gap 1162.7s · checks with no market quote 3171/37019 (book fallback used 12658) · bad close samples 165 · undelivered alerts 22 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 256/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 256/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 601/986 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 256 tickets at every delay (right 105/256): 5s -421.46 · 10s -427.86 · 20s -409.33 · 30s -321.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6210 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6164 | 66.0% | 65.4% | +0.006 | -0.005 to +0.017 | $+374.89 | NO EDGE |
| Lean (bet the side BTC is on now) | 6173 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+182.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3047 | 45.0% | 38.5% | +0.066 | +0.050 to +0.081 | $+1996.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1208 | 63.4% | 50.7% | +0.127 | +0.101 to +0.154 | $+1537.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (6588 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6527 | 65.9% | 64.3% | +0.015 | +0.005 to +0.026 | $+1004.57 | PASSES |
| Lean (bet the side BTC is on now) | 6540 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+485.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3725 | 37.9% | 33.1% | +0.049 | +0.035 to +0.062 | $+1809.92 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 721 | 63.0% | 51.0% | +0.120 | +0.086 to +0.154 | $+865.35 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1842 vs market 0.1885 -> **model is sharper**

## 3:00 left (6741 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6650 | 66.2% | 63.5% | +0.027 | +0.017 to +0.036 | $+1770.27 | PASSES |
| Lean (bet the side BTC is on now) | 6666 | 75.7% | 75.1% | +0.007 | -0.003 to +0.017 | $+446.13 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4188 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1595.75 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 246 | 85.4% | 72.3% | +0.131 | +0.087 to +0.176 | $+322.59 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7271 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6814 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1753.73 | PASSES |
| Lean (bet the side BTC is on now) | 6722 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1576.61 | PASSES |
| Edge (model beats the ask by 3c+) | 5425 | 22.0% | 20.0% | +0.021 | +0.012 to +0.029 | $+1116.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 210 | 91.4% | 72.5% | +0.189 | +0.151 to +0.228 | $+397.93 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1294 -> **model is sharper**

## 1:00 left (7195 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5413 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1691.29 | PASSES |
| Lean (bet the side BTC is on now) | 4527 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2314.68 | PASSES |
| Edge (model beats the ask by 3c+) | 6325 | 14.9% | 12.0% | +0.029 | +0.023 to +0.035 | $+1832.59 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7542, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7540, bias $-1.49, sd $34.03 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8292 | 4248 | 55% | 57% |
| 60%-70% | 7553 | 4625 | 65% | 71% |
| 70%-80% | 6037 | 4130 | 75% | 83% |
| 80%-90% | 12112 | 5596 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7528 | 33825 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7576 (7528 with decision logging, v16+)
- Markets with a signal: 2182
- Alerts attempted: 1009 · delivered: 987 · delivery failed: 22
- Simulated fills (quote available, size not verified): 256
- Expired alerts: 731 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 885 markets, would have won 611, +844.34 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 388 markets, would have won 312, +1062.09 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 935/987 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7922 · valid comparisons: 7188
- Missing/untrusted: 165 sampling gaps (>6s hole or <20 samples), 531 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $15.93, worst $559.71
- Coinbase would have named the wrong winner: 153/7188 (2.1%)
- Rounds settling within $10 of the target: 861, wrong winner 142 (16%)
- Rounds settling within $25 of the target: 2112, wrong winner 149 (7%)
- Rounds settling within $50 of the target: 3689, wrong winner 149 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 986 (goal: 300)
- Simulated paper trades: 256 · no-trade (expired/unconfirmed): 730
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/256 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -321.38 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 1009
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 489/986 | 497 | 0 | +468.77 |
| 10s | 426/986 | 560 | 0 | +322.26 |
| 20s | 353/986 | 633 | 0 | +8.48 |
| 30s | 256/986 | 730 | 0 | -321.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 721 · loops: 1189446 · loops over 5s: 71 (0.01%)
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
