# polybot report

Updated 2026-12-26 21:27 UTC | 40992 checkpoints logged | 37176 graded | 8331 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8283 settled rounds observed · 1119 alerts (1091 delivered) · **279 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 164/7907 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 817
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8283 rounds -> model sharper
3. **Simulated profit after fees:** -296.98 on 279 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.33
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 279 trades at the live 0.11 coefficient -320.67 · zero fee -147.22. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 548/1091 · 10s 479/1091 · 20s 380/1091 · 30s 279/1091
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 794 runs, stalls over 5s 84/1309862 loops, longest BTC price gap 1162.7s · checks with no market quote 3703/40720 (book fallback used 13993) · bad close samples 178 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 279/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 279/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 671/1090 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 279 tickets at every delay (right 117/279): 5s -385.31 · 10s -391.69 · 20s -384.75 · 30s -296.98. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 269, of which right 183/269. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6766 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6719 | 66.1% | 65.3% | +0.007 | -0.004 to +0.018 | $+491.13 | NO EDGE |
| Lean (bet the side BTC is on now) | 6729 | 67.9% | 67.5% | +0.004 | -0.007 to +0.015 | $+270.04 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3320 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2162.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1317 | 63.9% | 50.7% | +0.132 | +0.107 to +0.157 | $+1738.11 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (7180 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7117 | 65.9% | 64.3% | +0.017 | +0.007 to +0.027 | $+1189.09 | PASSES |
| Lean (bet the side BTC is on now) | 7132 | 72.6% | 71.8% | +0.009 | -0.001 to +0.019 | $+622.79 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4049 | 38.2% | 33.2% | +0.050 | +0.036 to +0.063 | $+2004.52 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 802 | 63.0% | 50.8% | +0.121 | +0.089 to +0.154 | $+974.40 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1883 -> **model is sharper**

## 3:00 left (7360 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7267 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1907.80 | PASSES |
| Lean (bet the side BTC is on now) | 7283 | 75.8% | 75.0% | +0.008 | -0.002 to +0.017 | $+551.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4530 | 32.1% | 28.3% | +0.037 | +0.026 to +0.049 | $+1688.18 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 261 | 85.8% | 72.2% | +0.136 | +0.093 to +0.179 | $+355.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1682 -> **model is sharper**

## 2:00 left (7958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7474 | 62.0% | 59.5% | +0.025 | +0.017 to +0.033 | $+1887.60 | PASSES |
| Lean (bet the side BTC is on now) | 7370 | 82.0% | 79.8% | +0.022 | +0.014 to +0.031 | $+1638.43 | PASSES |
| Edge (model beats the ask by 3c+) | 5920 | 22.3% | 20.0% | +0.022 | +0.014 to +0.031 | $+1324.48 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 230 | 90.4% | 72.2% | +0.182 | +0.144 to +0.220 | $+418.29 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1303 -> **model is sharper**

## 1:00 left (7912 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5987 | 50.2% | 47.2% | +0.030 | +0.022 to +0.037 | $+1780.57 | PASSES |
| Lean (bet the side BTC is on now) | 5011 | 86.7% | 81.8% | +0.049 | +0.040 to +0.058 | $+2469.21 | PASSES |
| Edge (model beats the ask by 3c+) | 6959 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1882.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0832 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8297, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8295, bias $-1.46, sd $32.89 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9115 | 4665 | 55% | 57% |
| 60%-70% | 8256 | 5055 | 65% | 71% |
| 70%-80% | 6579 | 4511 | 75% | 83% |
| 80%-90% | 13215 | 6129 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8283 | 36996 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8331 (8283 with decision logging, v16+)
- Markets with a signal: 2393
- Alerts attempted: 1119 · delivered: 1091 · delivery failed: 28
- Simulated fills (quote available, size not verified): 279
- Expired alerts: 812 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 955 markets, would have won 660, +931.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 422 markets, would have won 338, +1142.86 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 8 markets, would have won 3, -11.88 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1036/1091 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8724 · valid comparisons: 7907
- Missing/untrusted: 178 sampling gaps (>6s hole or <20 samples), 601 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.73, typical gap $15.22, worst $559.71
- Coinbase would have named the wrong winner: 164/7907 (2.1%)
- Rounds settling within $10 of the target: 972, wrong winner 153 (16%)
- Rounds settling within $25 of the target: 2374, wrong winner 160 (7%)
- Rounds settling within $50 of the target: 4129, wrong winner 160 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1090 (goal: 300)
- Simulated paper trades: 279 · no-trade (expired/unconfirmed): 811
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 117/279 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -296.98 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1119
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 548/1090 | 542 | 0 | +635.54 |
| 10s | 479/1090 | 611 | 0 | +460.74 |
| 20s | 380/1090 | 710 | 0 | +19.62 |
| 30s | 279/1090 | 811 | 0 | -296.98 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 794 · loops: 1309862 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
