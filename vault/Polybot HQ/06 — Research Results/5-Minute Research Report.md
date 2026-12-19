---
polybot_auto: true
updated: 2026-12-19 10:59 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-19 10:59 UTC | 31452 checkpoints logged | 29273 graded | 6396 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6348 settled rounds observed · 847 alerts (831 delivered) · **219 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6063 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 605
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 6348 rounds -> model sharper
3. **Simulated profit after fees:** -215.38 on 219 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.55 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 219 trades at the live 0.11 coefficient -234.26 · zero fee -95.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 414/831 · 10s 373/831 · 20s 313/831 · 30s 219/831
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 607 runs, stalls over 5s 60/1001388 loops, longest BTC price gap 21.8s · checks with no market quote 2067/31180 (book fallback used 11103) · bad close samples 127 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 219/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 219/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 511/830 delivered alerts (62%) vs average break-even 51% at the alert price.
- Same 219 tickets at every delay (right 93/219): 5s -283.40 · 10s -290.97 · 20s -284.51 · 30s -215.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 195, of which right 136/195. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5455 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5415 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+178.67 | NO EDGE |
| Lean (bet the side BTC is on now) | 5418 | 68.1% | 67.9% | +0.002 | -0.010 to +0.015 | $+129.84 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2670 | 44.1% | 37.9% | +0.062 | +0.045 to +0.078 | $+1644.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1023 | 63.5% | 50.6% | +0.129 | +0.101 to +0.158 | $+1324.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2033 vs market 0.2088 -> **model is sharper**

## 3:30 left (5765 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5712 | 65.8% | 64.6% | +0.013 | +0.001 to +0.024 | $+722.65 | PASSES |
| Lean (bet the side BTC is on now) | 5718 | 72.8% | 72.0% | +0.007 | -0.004 to +0.018 | $+413.76 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3261 | 37.0% | 32.5% | +0.045 | +0.030 to +0.059 | $+1457.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 615 | 63.1% | 51.0% | +0.121 | +0.084 to +0.158 | $+741.89 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1875 -> **model is sharper**

## 3:00 left (5859 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5778 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1441.46 | PASSES |
| Lean (bet the side BTC is on now) | 5786 | 75.9% | 75.4% | +0.005 | -0.005 to +0.016 | $+298.60 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3677 | 31.7% | 27.9% | +0.038 | +0.025 to +0.051 | $+1391.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 84.0% | 72.3% | +0.117 | +0.068 to +0.167 | $+249.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1680 -> **model is sharper**

## 2:00 left (6128 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5723 | 61.9% | 59.5% | +0.023 | +0.014 to +0.033 | $+1342.38 | PASSES |
| Lean (bet the side BTC is on now) | 5631 | 82.5% | 80.2% | +0.022 | +0.013 to +0.032 | $+1263.89 | PASSES |
| Edge (model beats the ask by 3c+) | 4590 | 21.4% | 19.4% | +0.019 | +0.010 to +0.029 | $+884.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 169 | 91.7% | 72.8% | +0.189 | +0.147 to +0.232 | $+320.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1275 vs market 0.1278 -> **model is sharper**

## 1:00 left (6066 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4523 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1326.96 | PASSES |
| Lean (bet the side BTC is on now) | 3753 | 86.9% | 81.9% | +0.050 | +0.040 to +0.061 | $+1888.26 | PASSES |
| Edge (model beats the ask by 3c+) | 5345 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1602.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0882 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6362, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6361, bias $-2.44, sd $31.76 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7081 | 3632 | 55% | 58% |
| 60%-70% | 6541 | 3965 | 65% | 70% |
| 70%-80% | 5225 | 3548 | 75% | 83% |
| 80%-90% | 10415 | 4776 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6348 | 29093 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6396 (6348 with decision logging, v16+)
- Markets with a signal: 1842
- Alerts attempted: 847 · delivered: 831 · delivery failed: 16
- Simulated fills (quote available, size not verified): 219
- Expired alerts: 612 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 765 markets, would have won 527, +740.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 323 markets, would have won 257, +858.77 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 780/831 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6668 · valid comparisons: 6063
- Missing/untrusted: 127 sampling gaps (>6s hole or <20 samples), 440 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.64, typical gap $7.01, worst $359.05
- Coinbase would have named the wrong winner: 127/6063 (2.1%)
- Rounds settling within $10 of the target: 681, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1678, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2978, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 830 (goal: 300)
- Simulated paper trades: 219 · no-trade (expired/unconfirmed): 611
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/219 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -215.38 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 847
- Coinbase trade -> we received it: median 992 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 414/830 | 416 | 0 | +555.68 |
| 10s | 373/830 | 457 | 0 | +456.90 |
| 20s | 313/830 | 517 | 0 | +146.74 |
| 30s | 219/830 | 611 | 0 | -215.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 607 · loops: 1001388 · loops over 5s: 60 (0.01%)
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
