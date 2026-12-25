# polybot report

Updated 2026-12-25 05:27 UTC | 38801 checkpoints logged | 35407 graded | 7884 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7836 settled rounds observed · 1072 alerts (1048 delivered) · **269 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 155/7481 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 782
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1576 on 7836 rounds -> model sharper
3. **Simulated profit after fees:** -298.23 on 269 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.53 to +0.31
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 269 trades at the live 0.11 coefficient -321.17 · zero fee -153.15. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 518/1048 · 10s 452/1048 · 20s 366/1048 · 30s 269/1048
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 752 runs, stalls over 5s 78/1240580 loops, longest BTC price gap 1162.7s · checks with no market quote 3279/38529 (book fallback used 13361) · bad close samples 171 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 269/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 269/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 644/1047 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 269 tickets at every delay (right 112/269): 5s -388.58 · 10s -394.98 · 20s -386.18 · 30s -298.23. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 249, of which right 170/249. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6470 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6424 | 66.0% | 65.3% | +0.006 | -0.005 to +0.018 | $+414.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 6433 | 67.9% | 67.5% | +0.003 | -0.008 to +0.014 | $+210.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3189 | 45.2% | 38.6% | +0.067 | +0.051 to +0.082 | $+2128.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1272 | 63.9% | 50.7% | +0.132 | +0.106 to +0.158 | $+1683.65 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2100 -> **model is sharper**

## 3:30 left (6864 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6803 | 66.0% | 64.3% | +0.017 | +0.006 to +0.027 | $+1137.15 | PASSES |
| Lean (bet the side BTC is on now) | 6816 | 72.5% | 71.8% | +0.007 | -0.003 to +0.018 | $+494.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3885 | 38.2% | 33.1% | +0.051 | +0.038 to +0.065 | $+1990.91 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 758 | 63.1% | 50.8% | +0.123 | +0.089 to +0.156 | $+928.98 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1887 -> **model is sharper**

## 3:00 left (7026 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6934 | 66.3% | 63.5% | +0.028 | +0.018 to +0.037 | $+1935.62 | PASSES |
| Lean (bet the side BTC is on now) | 6950 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+452.95 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4351 | 32.2% | 28.3% | +0.040 | +0.028 to +0.051 | $+1730.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 251 | 85.7% | 72.2% | +0.135 | +0.091 to +0.179 | $+338.54 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1657 vs market 0.1682 -> **model is sharper**

## 2:00 left (7561 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7092 | 62.0% | 59.4% | +0.025 | +0.017 to +0.034 | $+1792.41 | PASSES |
| Lean (bet the side BTC is on now) | 6994 | 82.2% | 79.8% | +0.024 | +0.015 to +0.032 | $+1671.42 | PASSES |
| Edge (model beats the ask by 3c+) | 5638 | 22.2% | 20.0% | +0.022 | +0.013 to +0.030 | $+1229.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 90.7% | 72.4% | +0.183 | +0.143 to +0.222 | $+391.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1298 -> **model is sharper**

## 1:00 left (7486 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5637 | 50.0% | 47.0% | +0.030 | +0.022 to +0.038 | $+1710.43 | PASSES |
| Lean (bet the side BTC is on now) | 4714 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2335.49 | PASSES |
| Edge (model beats the ask by 3c+) | 6584 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1910.67 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7850, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7848, bias $-1.49, sd $33.58 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8643 | 4426 | 55% | 57% |
| 60%-70% | 7861 | 4812 | 65% | 71% |
| 70%-80% | 6264 | 4287 | 75% | 83% |
| 80%-90% | 12628 | 5827 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7836 | 35227 | 0.1537 | 0.1576 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7884 (7836 with decision logging, v16+)
- Markets with a signal: 2287
- Alerts attempted: 1072 · delivered: 1048 · delivery failed: 24
- Simulated fills (quote available, size not verified): 269
- Expired alerts: 779 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 915 markets, would have won 632, +889.90 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 401 markets, would have won 321, +1088.11 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 993/1048 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8263 · valid comparisons: 7481
- Missing/untrusted: 171 sampling gaps (>6s hole or <20 samples), 573 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $15.63, worst $559.71
- Coinbase would have named the wrong winner: 155/7481 (2.1%)
- Rounds settling within $10 of the target: 884, wrong winner 144 (16%)
- Rounds settling within $25 of the target: 2203, wrong winner 151 (7%)
- Rounds settling within $50 of the target: 3852, wrong winner 151 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1047 (goal: 300)
- Simulated paper trades: 269 · no-trade (expired/unconfirmed): 778
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 112/269 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -298.23 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1072
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 518/1047 | 529 | 0 | +590.54 |
| 10s | 452/1047 | 595 | 0 | +434.43 |
| 20s | 366/1047 | 681 | 0 | +31.63 |
| 30s | 269/1047 | 778 | 0 | -298.23 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 752 · loops: 1240580 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
