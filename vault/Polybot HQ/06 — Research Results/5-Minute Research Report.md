---
polybot_auto: true
updated: 2026-12-31 07:19 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-31 06:53 UTC | 46682 checkpoints logged | 41213 graded | 9478 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9430 settled rounds observed · 1227 alerts (1192 delivered) · **309 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 183/9008 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 924
2. **Model vs market accuracy (Brier, lower is better):** model 0.1531 vs market 0.1569 on 9430 rounds -> model sharper
3. **Simulated profit after fees:** -335.59 on 309 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.41 to +0.24
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 309 trades at the live 0.11 coefficient -361.86 · zero fee -169.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 617/1192 · 10s 540/1192 · 20s 415/1192 · 30s 309/1192
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 904 runs, stalls over 5s 96/1491320 loops, longest BTC price gap 1162.7s · checks with no market quote 5357/46410 (book fallback used 14896) · bad close samples 196 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 309/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 309/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 727/1191 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 309 tickets at every delay (right 129/309): 5s -427.28 · 10s -435.72 · 20s -423.48 · 30s -335.59. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 308, of which right 208/308. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7319 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7271 | 66.1% | 65.3% | +0.007 | -0.003 to +0.018 | $+537.26 | NO EDGE |
| Lean (bet the side BTC is on now) | 7282 | 68.0% | 67.6% | +0.005 | -0.006 to +0.015 | $+329.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3578 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2327.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1420 | 64.2% | 50.7% | +0.134 | +0.110 to +0.159 | $+1907.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2094 -> **model is sharper**

## 3:30 left (7821 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7757 | 65.7% | 64.2% | +0.015 | +0.005 to +0.025 | $+1171.15 | PASSES |
| Lean (bet the side BTC is on now) | 7772 | 72.5% | 71.7% | +0.008 | -0.001 to +0.018 | $+635.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4394 | 38.2% | 33.4% | +0.048 | +0.035 to +0.060 | $+2095.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 894 | 62.4% | 51.0% | +0.114 | +0.083 to +0.145 | $+1021.14 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1883 -> **model is sharper**

## 3:00 left (8061 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7961 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1944.44 | PASSES |
| Lean (bet the side BTC is on now) | 7975 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+676.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4956 | 32.3% | 28.5% | +0.039 | +0.028 to +0.050 | $+1922.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 285 | 86.0% | 72.2% | +0.138 | +0.097 to +0.178 | $+392.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (8996 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8440 | 61.6% | 59.2% | +0.024 | +0.016 to +0.031 | $+2003.89 | PASSES |
| Lean (bet the side BTC is on now) | 8317 | 81.7% | 79.6% | +0.021 | +0.013 to +0.029 | $+1722.85 | PASSES |
| Edge (model beats the ask by 3c+) | 6710 | 22.5% | 20.1% | +0.025 | +0.017 to +0.033 | $+1649.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 267 | 90.6% | 72.1% | +0.186 | +0.150 to +0.221 | $+495.43 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1304 vs market 0.1312 -> **model is sharper**

## 1:00 left (9016 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6817 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2172.72 | PASSES |
| Lean (bet the side BTC is on now) | 5717 | 86.5% | 81.4% | +0.051 | +0.043 to +0.060 | $+2934.53 | PASSES |
| Edge (model beats the ask by 3c+) | 7938 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+2232.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0841 vs market 0.0905 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9444, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9442, bias $-1.32, sd $31.33 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10030 | 5172 | 55% | 57% |
| 60%-70% | 9096 | 5593 | 65% | 71% |
| 70%-80% | 7307 | 5041 | 75% | 83% |
| 80%-90% | 14769 | 6922 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9430 | 41033 | 0.1531 | 0.1569 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9478 (9430 with decision logging, v16+)
- Markets with a signal: 2626
- Alerts attempted: 1227 · delivered: 1192 · delivery failed: 35
- Simulated fills (quote available, size not verified): 309
- Expired alerts: 883 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1056 markets, would have won 736, +1072.21 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 453 markets, would have won 365, +1237.29 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1134/1192 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9932 · valid comparisons: 9008
- Missing/untrusted: 196 sampling gaps (>6s hole or <20 samples), 690 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.60, typical gap $14.30, worst $559.71
- Coinbase would have named the wrong winner: 183/9008 (2.0%)
- Rounds settling within $10 of the target: 1173, wrong winner 172 (15%)
- Rounds settling within $25 of the target: 2797, wrong winner 179 (6%)
- Rounds settling within $50 of the target: 4821, wrong winner 179 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1191 (goal: 300)
- Simulated paper trades: 309 · no-trade (expired/unconfirmed): 882
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/309 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -335.59 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1227
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 617/1191 | 574 | 0 | +689.07 |
| 10s | 540/1191 | 651 | 0 | +503.90 |
| 20s | 415/1191 | 776 | 0 | +13.68 |
| 30s | 309/1191 | 882 | 0 | -335.59 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 904 · loops: 1491320 · loops over 5s: 96 (0.01%)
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
