# polybot report

Updated 2026-12-03 14:29 UTC | 11033 checkpoints logged | 10658 graded | 2249 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 2201 settled rounds observed · 342 alerts (336 delivered) · **105 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 77/2134 valid rounds (3.6%) where Coinbase points at the wrong winner · missing 128
2. **Model vs market accuracy (Brier, lower is better):** model 0.1564 vs market 0.1586 on 2201 rounds -> model sharper
3. **Simulated profit after fees:** -160.66 on 105 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -3.73 to +0.67
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 105 trades at the live 0.11 coefficient -169.65 · zero fee -103.85. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 172/336 · 10s 162/336 · 20s 144/336 · 30s 105/336
5. **Max drawdown:** -208.79
6. **Loop health and missing data:** 206 runs, stalls over 5s 20/339836 loops, longest BTC price gap 21.8s · checks with no market quote 279/10761 (book fallback used 4438) · bad close samples 44 · undelivered alerts 6 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 105/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 105/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 197/336 delivered alerts (59%) vs average break-even 51% at the alert price.
- Same 105 tickets at every delay (right 43/105): 5s -176.69 · 10s -178.78 · 20s -173.53 · 30s -160.66. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 67, of which right 42/67. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2053 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2041 | 67.0% | 65.8% | +0.012 | -0.008 to +0.032 | $+241.73 | NO EDGE |
| Lean (bet the side BTC is on now) | 2044 | 67.5% | 68.1% | -0.005 | -0.025 to +0.014 | $-111.91 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1080 | 45.4% | 39.5% | +0.059 | +0.033 to +0.086 | $+638.12 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 460 | 62.4% | 51.3% | +0.111 | +0.067 to +0.155 | $+509.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2097 -> **model is sharper**

## 3:30 left (2153 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2132 | 66.0% | 64.6% | +0.015 | -0.004 to +0.033 | $+312.92 | NO EDGE |
| Lean (bet the side BTC is on now) | 2138 | 72.5% | 72.1% | +0.003 | -0.015 to +0.022 | $+69.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1269 | 36.6% | 33.2% | +0.034 | +0.010 to +0.057 | $+425.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 235 | 56.6% | 50.7% | +0.059 | -0.003 to +0.122 | $+139.63 | INCONCLUSIVE (need 300+) |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1865 -> **model is sharper**

## 3:00 left (2161 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2129 | 67.0% | 64.0% | +0.031 | +0.013 to +0.048 | $+649.83 | PASSES |
| Lean (bet the side BTC is on now) | 2132 | 75.9% | 75.7% | +0.002 | -0.015 to +0.020 | $+49.94 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1402 | 32.0% | 28.9% | +0.030 | +0.010 to +0.051 | $+425.26 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 105 | 85.7% | 72.0% | +0.137 | +0.068 to +0.205 | $+143.70 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1644 vs market 0.1654 -> **model is sharper**

## 2:00 left (2162 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2001 | 60.6% | 59.2% | +0.014 | -0.002 to +0.030 | $+280.91 | NO EDGE |
| Lean (bet the side BTC is on now) | 1958 | 81.4% | 80.7% | +0.008 | -0.009 to +0.024 | $+148.37 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1637 | 20.9% | 19.4% | +0.015 | -0.000 to +0.031 | $+252.21 | NO EDGE |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 59 | 86.4% | 72.7% | +0.137 | +0.048 to +0.226 | $+80.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1296 vs market 0.1289 -> **market is sharper**

## 1:00 left (2129 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 1556 | 48.6% | 45.9% | +0.027 | +0.011 to +0.042 | $+413.26 | PASSES |
| Lean (bet the side BTC is on now) | 1277 | 84.8% | 81.5% | +0.033 | +0.015 to +0.052 | $+427.17 | PASSES |
| Edge (model beats the ask by 3c+) | 1900 | 14.0% | 11.4% | +0.026 | +0.014 to +0.038 | $+494.56 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0882 vs market 0.0916 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=2244, bias $-0.02, sd $0.35 (set BASIS_SD near 0)
- spot at open: n=2243, bias $-5.51, sd $26.35 (set BASIS_SD near 26)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 2489 | 1264 | 55% | 56% |
| 60%-70% | 2315 | 1394 | 65% | 70% |
| 70%-80% | 1940 | 1281 | 75% | 80% |
| 80%-90% | 3903 | 1684 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 2201 | 10478 | 0.1564 | 0.1586 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 2249 (2201 with decision logging, v16+)
- Markets with a signal: 769
- Alerts attempted: 342 · delivered: 336 · delivery failed: 6
- Simulated fills (quote available, size not verified): 105
- Expired alerts: 231 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 307 markets, would have won 198, +149.50 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 162 markets, would have won 125, +396.01 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 18 markets, would have won 12, +11.28 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 303/336 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 2262 · valid comparisons: 2134
- Missing/untrusted: 44 sampling gaps (>6s hole or <20 samples), 76 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.72, typical gap $5.83, worst $109.38
- Coinbase would have named the wrong winner: 77/2134 (3.6%)
- Rounds settling within $10 of the target: 277, wrong winner 72 (26%)
- Rounds settling within $25 of the target: 689, wrong winner 77 (11%)
- Rounds settling within $50 of the target: 1181, wrong winner 77 (7%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 336 (goal: 300)
- Simulated paper trades: 105 · no-trade (expired/unconfirmed): 231
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 43/105 = 41% vs break-even 45.2% (price paid + fee)
- Paper P&L after fees: -160.66 at $10 a trade · max drawdown: -208.79

## Ticket speed (measured, not assumed)

- Tickets: 342
- Coinbase trade -> we received it: median 1001 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 72 ms (worst 278)
- Decision -> Discord accepted: median 1571 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 172/336 | 164 | 0 | -14.45 |
| 10s | 162/336 | 174 | 0 | -39.12 |
| 20s | 144/336 | 192 | 0 | -61.54 |
| 30s | 105/336 | 231 | 0 | -160.66 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 206 · loops: 339836 · loops over 5s: 20 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
