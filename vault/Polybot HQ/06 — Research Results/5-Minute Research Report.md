---
polybot_auto: true
updated: 2026-12-19 13:27 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 12:53 UTC | 31558 checkpoints logged | 29347 graded | 6418 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6370 settled rounds observed · 849 alerts (833 delivered) · **219 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6083 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 607
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 6370 rounds -> model sharper
3. **Simulated profit after fees:** -215.38 on 219 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.55 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 219 trades at the live 0.11 coefficient -234.26 · zero fee -95.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 415/833 · 10s 373/833 · 20s 313/833 · 30s 219/833
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 609 runs, stalls over 5s 60/1004688 loops, longest BTC price gap 21.8s · checks with no market quote 2102/31286 (book fallback used 11114) · bad close samples 128 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 219/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 219/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 512/832 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 219 tickets at every delay (right 93/219): 5s -283.40 · 10s -290.97 · 20s -284.51 · 30s -215.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5463 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5423 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+179.12 | NO EDGE |
| Lean (bet the side BTC is on now) | 5426 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+122.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2674 | 44.1% | 37.9% | +0.062 | +0.045 to +0.079 | $+1659.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1024 | 63.6% | 50.6% | +0.130 | +0.101 to +0.159 | $+1330.01 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2089 -> **model is sharper**

## 3:30 left (5777 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5724 | 65.8% | 64.6% | +0.012 | +0.001 to +0.024 | $+708.67 | PASSES |
| Lean (bet the side BTC is on now) | 5730 | 72.7% | 72.0% | +0.007 | -0.004 to +0.018 | $+400.69 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3270 | 36.9% | 32.5% | +0.044 | +0.030 to +0.059 | $+1448.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 617 | 63.0% | 51.0% | +0.120 | +0.083 to +0.157 | $+740.52 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1875 -> **model is sharper**

## 3:00 left (5871 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5790 | 66.1% | 63.7% | +0.025 | +0.014 to +0.035 | $+1426.67 | PASSES |
| Lean (bet the side BTC is on now) | 5798 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+266.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3687 | 31.7% | 27.8% | +0.038 | +0.025 to +0.051 | $+1402.80 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 84.0% | 72.3% | +0.117 | +0.068 to +0.167 | $+249.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1655 vs market 0.1681 -> **model is sharper**

## 2:00 left (6149 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5743 | 61.9% | 59.5% | +0.024 | +0.015 to +0.033 | $+1370.88 | PASSES |
| Lean (bet the side BTC is on now) | 5651 | 82.4% | 80.2% | +0.022 | +0.012 to +0.031 | $+1231.85 | PASSES |
| Edge (model beats the ask by 3c+) | 4607 | 21.4% | 19.5% | +0.020 | +0.010 to +0.029 | $+904.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 170 | 91.8% | 72.8% | +0.190 | +0.148 to +0.232 | $+322.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1276 vs market 0.1279 -> **model is sharper**

## 1:00 left (6087 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4541 | 49.3% | 46.3% | +0.030 | +0.021 to +0.038 | $+1343.18 | PASSES |
| Lean (bet the side BTC is on now) | 3770 | 86.9% | 81.9% | +0.050 | +0.040 to +0.061 | $+1899.85 | PASSES |
| Edge (model beats the ask by 3c+) | 5363 | 14.8% | 11.8% | +0.030 | +0.024 to +0.037 | $+1627.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0884 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6384, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6383, bias $-2.44, sd $31.72 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7093 | 3641 | 55% | 57% |
| 60%-70% | 6559 | 3976 | 65% | 70% |
| 70%-80% | 5233 | 3554 | 75% | 83% |
| 80%-90% | 10451 | 4792 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6370 | 29167 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6418 (6370 with decision logging, v16+)
- Markets with a signal: 1846
- Alerts attempted: 849 · delivered: 833 · delivery failed: 16
- Simulated fills (quote available, size not verified): 219
- Expired alerts: 614 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 767 markets, would have won 529, +748.72 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 323 markets, would have won 257, +858.77 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 782/833 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6690 · valid comparisons: 6083
- Missing/untrusted: 128 sampling gaps (>6s hole or <20 samples), 441 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.64, typical gap $7.00, worst $359.05
- Coinbase would have named the wrong winner: 127/6083 (2.1%)
- Rounds settling within $10 of the target: 688, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1689, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2994, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 832 (goal: 300)
- Simulated paper trades: 219 · no-trade (expired/unconfirmed): 613
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/219 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -215.38 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 849
- Coinbase trade -> we received it: median 994 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 415/832 | 417 | 0 | +545.27 |
| 10s | 373/832 | 459 | 0 | +456.90 |
| 20s | 313/832 | 519 | 0 | +146.74 |
| 30s | 219/832 | 613 | 0 | -215.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 609 · loops: 1004688 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
