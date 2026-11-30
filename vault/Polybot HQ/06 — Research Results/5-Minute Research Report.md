---
polybot_auto: true
updated: 2026-11-30 17:15 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-11-30 16:44 UTC | 7122 checkpoints logged | 6860 graded | 1447 windows settled

PAPER ONLY. P&L is per $1 share after the taker fee; Total assumes 10 shares per bet. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 1399 settled rounds observed · 256 alerts (251 delivered) · **86 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 56/1364 valid rounds (4.1%) where Coinbase points at the wrong winner · missing 76
2. **Model vs market accuracy (Brier, lower is better):** model 0.1575 vs market 0.1599 on 1399 rounds -> model sharper
3. **Simulated profit after fees:** -77.47 on 86 trades of $10 · win rate 44% vs break-even 46%, 95% range per trade -3.35 to +1.54
4. **Quote available at simulated tap (size not verified):** 5s 126/251 · 10s 122/251 · 20s 110/251 · 30s 86/251
5. **Max drawdown:** -140.03
6. **Loop health and missing data:** 131 runs, stalls over 5s 19/216096 loops, longest BTC price gap 21.8s · checks with no market quote 165/6850 (book fallback used 2768) · bad close samples 33 · undelivered alerts 5 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 86/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 86/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 146/251 delivered alerts (58%) vs average break-even 51% at the alert price.
- Same 86 tickets at every delay (right 38/86): 5s -99.28 · 10s -101.29 · 20s -90.17 · 30s -77.47. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 40, of which right 25/40. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (1338 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1335 | 67.8% | 65.1% | +0.027 | +0.002 to +0.051 | $+356.55 | PASSES |
| Lean (bet the side BTC is on now) | 1338 | 67.5% | 67.1% | +0.004 | -0.021 to +0.028 | $+52.20 | NO EDGE |
| Edge (model beats the ask by 3c+) | 732 | 49.5% | 42.4% | +0.071 | +0.038 to +0.103 | $+517.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 356 | 64.0% | 51.8% | +0.123 | +0.073 to +0.172 | $+436.23 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2105 -> **model is sharper**

## 3:30 left (1377 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1369 | 65.4% | 64.0% | +0.014 | -0.009 to +0.037 | $+192.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 1375 | 70.8% | 71.3% | -0.005 | -0.028 to +0.018 | $-68.78 | NO EDGE |
| Edge (model beats the ask by 3c+) | 809 | 39.1% | 36.1% | +0.029 | -0.000 to +0.059 | $+237.97 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 159 | 54.1% | 51.3% | +0.028 | -0.048 to +0.104 | $+44.04 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1880 vs market 0.1889 -> **model is sharper**

## 3:00 left (1384 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1373 | 66.1% | 62.8% | +0.032 | +0.011 to +0.054 | $+444.32 | PASSES |
| Lean (bet the side BTC is on now) | 1375 | 75.1% | 74.5% | +0.005 | -0.016 to +0.027 | $+75.00 | NO EDGE |
| Edge (model beats the ask by 3c+) | 886 | 34.7% | 31.2% | +0.034 | +0.008 to +0.061 | $+305.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 81 | 85.2% | 72.1% | +0.131 | +0.053 to +0.209 | $+106.09 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1672 vs market 0.1698 -> **model is sharper**

## 2:00 left (1391 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1307 | 60.4% | 58.4% | +0.019 | -0.000 to +0.039 | $+252.95 | NO EDGE |
| Lean (bet the side BTC is on now) | 1278 | 82.1% | 79.8% | +0.022 | +0.003 to +0.042 | $+287.33 | PASSES |
| Edge (model beats the ask by 3c+) | 1037 | 22.7% | 20.9% | +0.018 | -0.002 to +0.038 | $+184.42 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 42 | 85.7% | 73.3% | +0.124 | +0.018 to +0.230 | $+52.03 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1280 -> **market is sharper**

## 1:00 left (1370 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1029 | 48.5% | 46.9% | +0.016 | -0.003 to +0.035 | $+159.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 854 | 84.9% | 81.3% | +0.036 | +0.013 to +0.059 | $+308.44 | PASSES |
| Edge (model beats the ask by 3c+) | 1216 | 13.9% | 11.5% | +0.024 | +0.010 to +0.039 | $+292.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0884 vs market 0.0919 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=1447, bias $-0.03, sd $0.43 (set BASIS_SD near 0)
- spot at open: n=1446, bias $-6.35, sd $22.32 (set BASIS_SD near 22)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 1645 | 832 | 55% | 56% |
| 60%-70% | 1488 | 891 | 65% | 69% |
| 70%-80% | 1273 | 837 | 75% | 80% |
| 80%-90% | 2443 | 1049 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 1399 | 6680 | 0.1575 | 0.1599 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 1447 (1399 with decision logging, v16+)
- Markets with a signal: 564
- Alerts attempted: 256 · delivered: 251 · delivery failed: 5
- Simulated fills (quote available, size not verified): 86
- Expired alerts: 165 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 224 markets, would have won 148, +127.37 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 118 markets, would have won 89, +268.88 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 14 markets, would have won 11, +24.76 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 225/251 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 1440 · valid comparisons: 1364
- Missing/untrusted: 33 sampling gaps (>6s hole or <20 samples), 43 not settled yet, 0 without a published settlement price
- Coinbase minus settlement: bias $-5.40, typical gap $5.31, worst $23.86
- Coinbase would have named the wrong winner: 56/1364 (4.1%)
- Rounds settling within $10 of the target: 195, wrong winner 52 (27%)
- Rounds settling within $25 of the target: 495, wrong winner 56 (11%)
- Rounds settling within $50 of the target: 826, wrong winner 56 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 251 (goal: 300)
- Simulated paper trades: 86 · no-trade (expired/unconfirmed): 165
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 38/86 = 44% vs break-even 46.4% (price paid + fee)
- Paper P&L after fees: -77.47 at $10 a trade · max drawdown: -140.03

## Ticket speed (measured, not assumed)

- Tickets: 256
- Coinbase trade -> we received it: median 1027 ms (worst 9865)
- Coinbase request round trip: median 15 ms (worst 106)
- Polymarket quote round trip: median 26 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 240)
- Decision -> Discord accepted: median 1541 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 126/251 | 125 | 0 | -13.61 |
| 10s | 122/251 | 129 | 0 | -40.66 |
| 20s | 110/251 | 141 | 0 | -30.79 |
| 30s | 86/251 | 165 | 0 | -77.47 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 131 · loops: 216096 · loops over 5s: 19 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
