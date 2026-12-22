---
polybot_auto: true
updated: 2026-12-22 02:51 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-22 02:17 UTC | 34792 checkpoints logged | 31982 graded | 7074 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7026 settled rounds observed · 941 alerts (922 delivered) · **240 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6708 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 686
2. **Model vs market accuracy (Brier, lower is better):** model 0.1539 vs market 0.1576 on 7026 rounds -> model sharper
3. **Simulated profit after fees:** -272.30 on 240 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.64 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 240 trades at the live 0.11 coefficient -292.89 · zero fee -142.02. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 455/922 · 10s 400/922 · 20s 336/922 · 30s 240/922
5. **Max drawdown:** -320.43
6. **Loop health and missing data:** 673 runs, stalls over 5s 65/1110267 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34520 (book fallback used 11930) · bad close samples 154 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 240/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 240/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 565/921 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 240 tickets at every delay (right 100/240): 5s -368.47 · 10s -374.09 · 20s -360.25 · 30s -272.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 215, of which right 145/215. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5892 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5846 | 66.0% | 65.4% | +0.005 | -0.006 to +0.017 | $+315.10 | NO EDGE |
| Lean (bet the side BTC is on now) | 5855 | 68.0% | 67.6% | +0.003 | -0.008 to +0.015 | $+188.34 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2903 | 44.7% | 38.3% | +0.065 | +0.049 to +0.081 | $+1878.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1134 | 63.5% | 50.6% | +0.129 | +0.101 to +0.156 | $+1458.84 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2094 -> **model is sharper**

## 3:30 left (6236 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6176 | 65.9% | 64.4% | +0.014 | +0.003 to +0.025 | $+866.67 | PASSES |
| Lean (bet the side BTC is on now) | 6189 | 72.6% | 71.9% | +0.008 | -0.003 to +0.019 | $+479.02 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3535 | 37.6% | 32.9% | +0.047 | +0.033 to +0.061 | $+1658.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 682 | 63.0% | 51.0% | +0.121 | +0.085 to +0.156 | $+822.48 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1883 -> **model is sharper**

## 3:00 left (6356 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6268 | 66.0% | 63.6% | +0.024 | +0.014 to +0.034 | $+1492.69 | PASSES |
| Lean (bet the side BTC is on now) | 6283 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+373.62 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3974 | 31.8% | 28.1% | +0.037 | +0.025 to +0.049 | $+1464.66 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 227 | 84.1% | 72.3% | +0.119 | +0.071 to +0.167 | $+269.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1682 -> **model is sharper**

## 2:00 left (6786 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6349 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1649.10 | PASSES |
| Lean (bet the side BTC is on now) | 6264 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1424.65 | PASSES |
| Edge (model beats the ask by 3c+) | 5071 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1017.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 198 | 90.9% | 72.5% | +0.184 | +0.144 to +0.225 | $+365.26 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1292 -> **model is sharper**

## 1:00 left (6712 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5039 | 49.7% | 46.6% | +0.031 | +0.023 to +0.040 | $+1568.20 | PASSES |
| Lean (bet the side BTC is on now) | 4206 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2110.62 | PASSES |
| Edge (model beats the ask by 3c+) | 5900 | 14.9% | 11.9% | +0.031 | +0.024 to +0.037 | $+1809.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0826 vs market 0.0897 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7040, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=7038, bias $-1.45, sd $34.86 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7790 | 3990 | 55% | 57% |
| 60%-70% | 7125 | 4342 | 65% | 70% |
| 70%-80% | 5684 | 3880 | 75% | 83% |
| 80%-90% | 11372 | 5240 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7026 | 31802 | 0.1539 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7074 (7026 with decision logging, v16+)
- Markets with a signal: 2050
- Alerts attempted: 941 · delivered: 922 · delivery failed: 19
- Simulated fills (quote available, size not verified): 240
- Expired alerts: 682 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 833 markets, would have won 572, +779.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 372 markets, would have won 297, +995.43 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 41 markets, would have won 31, +51.61 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 870/922 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7394 · valid comparisons: 6708
- Missing/untrusted: 154 sampling gaps (>6s hole or <20 samples), 494 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.80, typical gap $16.48, worst $559.71
- Coinbase would have named the wrong winner: 146/6708 (2.2%)
- Rounds settling within $10 of the target: 796, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1952, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3413, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 921 (goal: 300)
- Simulated paper trades: 240 · no-trade (expired/unconfirmed): 681
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 100/240 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -272.30 at $10 a trade · max drawdown: -320.43

## Ticket speed (measured, not assumed)

- Tickets: 941
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 455/921 | 466 | 0 | +449.16 |
| 10s | 400/921 | 521 | 0 | +353.56 |
| 20s | 336/921 | 585 | 0 | +68.13 |
| 30s | 240/921 | 681 | 0 | -272.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 673 · loops: 1110267 · loops over 5s: 65 (0.01%)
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
