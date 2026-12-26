# polybot report

Updated 2026-12-26 19:32 UTC | 40888 checkpoints logged | 37115 graded | 8310 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8262 settled rounds observed · 1116 alerts (1088 delivered) · **276 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 163/7886 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 816
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 8262 rounds -> model sharper
3. **Simulated profit after fees:** -311.10 on 276 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.53 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 276 trades at the live 0.11 coefficient -334.52 · zero fee -163.05. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 545/1088 · 10s 476/1088 · 20s 377/1088 · 30s 276/1088
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 792 runs, stalls over 5s 84/1306562 loops, longest BTC price gap 1162.7s · checks with no market quote 3662/40616 (book fallback used 13977) · bad close samples 178 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 276/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 276/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 669/1087 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 276 tickets at every delay (right 115/276): 5s -399.64 · 10s -406.02 · 20s -399.08 · 30s -311.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 269, of which right 183/269. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6760 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6713 | 66.1% | 65.3% | +0.008 | -0.003 to +0.019 | $+511.27 | NO EDGE |
| Lean (bet the side BTC is on now) | 6723 | 68.0% | 67.5% | +0.004 | -0.007 to +0.015 | $+280.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3318 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2161.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1315 | 64.0% | 50.7% | +0.132 | +0.107 to +0.158 | $+1737.46 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (7173 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7111 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1198.03 | PASSES |
| Lean (bet the side BTC is on now) | 7125 | 72.6% | 71.8% | +0.009 | -0.001 to +0.019 | $+626.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4045 | 38.2% | 33.2% | +0.050 | +0.037 to +0.063 | $+2011.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 801 | 62.9% | 50.8% | +0.121 | +0.088 to +0.154 | $+969.13 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7351 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7258 | 66.1% | 63.5% | +0.026 | +0.017 to +0.036 | $+1915.76 | PASSES |
| Lean (bet the side BTC is on now) | 7274 | 75.8% | 75.0% | +0.008 | -0.002 to +0.017 | $+553.72 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4526 | 32.1% | 28.3% | +0.037 | +0.026 to +0.049 | $+1692.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 261 | 85.8% | 72.2% | +0.136 | +0.093 to +0.179 | $+355.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1682 -> **model is sharper**

## 2:00 left (7939 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7455 | 62.0% | 59.5% | +0.025 | +0.017 to +0.033 | $+1882.68 | PASSES |
| Lean (bet the side BTC is on now) | 7351 | 82.0% | 79.8% | +0.022 | +0.014 to +0.030 | $+1625.78 | PASSES |
| Edge (model beats the ask by 3c+) | 5909 | 22.3% | 20.0% | +0.022 | +0.014 to +0.031 | $+1329.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 230 | 90.4% | 72.2% | +0.182 | +0.144 to +0.220 | $+418.29 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1295 vs market 0.1303 -> **model is sharper**

## 1:00 left (7892 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5968 | 50.2% | 47.2% | +0.030 | +0.022 to +0.038 | $+1785.55 | PASSES |
| Lean (bet the side BTC is on now) | 4993 | 86.8% | 81.8% | +0.050 | +0.040 to +0.059 | $+2477.45 | PASSES |
| Edge (model beats the ask by 3c+) | 6942 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1892.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0831 vs market 0.0887 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8276, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8274, bias $-1.46, sd $32.93 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9092 | 4654 | 55% | 57% |
| 60%-70% | 8243 | 5047 | 65% | 71% |
| 70%-80% | 6569 | 4503 | 75% | 83% |
| 80%-90% | 13200 | 6120 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8262 | 36935 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8310 (8262 with decision logging, v16+)
- Markets with a signal: 2390
- Alerts attempted: 1116 · delivered: 1088 · delivery failed: 28
- Simulated fills (quote available, size not verified): 276
- Expired alerts: 812 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 955 markets, would have won 660, +931.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 422 markets, would have won 338, +1142.86 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 8 markets, would have won 3, -11.88 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 53 markets, would have won 43, +92.32 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1033/1088 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8702 · valid comparisons: 7886
- Missing/untrusted: 178 sampling gaps (>6s hole or <20 samples), 600 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.74, typical gap $15.24, worst $559.71
- Coinbase would have named the wrong winner: 163/7886 (2.1%)
- Rounds settling within $10 of the target: 962, wrong winner 152 (16%)
- Rounds settling within $25 of the target: 2359, wrong winner 159 (7%)
- Rounds settling within $50 of the target: 4109, wrong winner 159 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1087 (goal: 300)
- Simulated paper trades: 276 · no-trade (expired/unconfirmed): 811
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 115/276 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -311.10 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1116
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 545/1087 | 542 | 0 | +621.21 |
| 10s | 476/1087 | 611 | 0 | +446.41 |
| 20s | 377/1087 | 710 | 0 | +5.29 |
| 30s | 276/1087 | 811 | 0 | -311.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 792 · loops: 1306562 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
