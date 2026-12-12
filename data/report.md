# polybot report

Updated 2026-12-12 03:22 UTC | 22099 checkpoints logged | 20963 graded | 4490 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4442 settled rounds observed · 658 alerts (648 delivered) · **165 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 98/4246 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 390
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1583 on 4442 rounds -> model sharper
3. **Simulated profit after fees:** -166.92 on 165 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.81 to +0.78
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 165 trades at the live 0.11 coefficient -181.11 · zero fee -77.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 288/648 · 10s 267/648 · 20s 228/648 · 30s 165/648
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 422 runs, stalls over 5s 39/696192 loops, longest BTC price gap 21.8s · checks with no market quote 1021/21827 (book fallback used 8122) · bad close samples 90 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 165/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 165/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 395/647 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 165 tickets at every delay (right 70/165): 5s -202.45 · 10s -210.24 · 20s -200.91 · 30s -166.92. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3955 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3915 | 65.8% | 65.5% | +0.003 | -0.011 to +0.018 | $+126.54 | NO EDGE |
| Lean (bet the side BTC is on now) | 3918 | 67.8% | 67.7% | +0.001 | -0.013 to +0.016 | $+48.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1991 | 45.1% | 38.0% | +0.070 | +0.051 to +0.090 | $+1397.98 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 781 | 63.4% | 50.6% | +0.128 | +0.095 to +0.161 | $+1000.92 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2047 vs market 0.2116 -> **model is sharper**

## 3:30 left (4205 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4153 | 66.3% | 64.3% | +0.020 | +0.007 to +0.033 | $+826.53 | PASSES |
| Lean (bet the side BTC is on now) | 4159 | 72.6% | 71.8% | +0.009 | -0.004 to +0.022 | $+361.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2412 | 38.0% | 32.8% | +0.052 | +0.035 to +0.069 | $+1256.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 473 | 63.0% | 51.4% | +0.116 | +0.074 to +0.158 | $+548.61 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1837 vs market 0.1883 -> **model is sharper**

## 3:00 left (4254 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4181 | 66.8% | 63.5% | +0.033 | +0.021 to +0.046 | $+1399.78 | PASSES |
| Lean (bet the side BTC is on now) | 4185 | 75.9% | 75.3% | +0.006 | -0.006 to +0.018 | $+251.75 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2690 | 32.2% | 28.1% | +0.041 | +0.027 to +0.056 | $+1113.36 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 159 | 86.2% | 72.3% | +0.139 | +0.084 to +0.193 | $+220.46 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1652 vs market 0.1682 -> **model is sharper**

## 2:00 left (4295 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3974 | 61.9% | 59.5% | +0.024 | +0.013 to +0.035 | $+957.43 | PASSES |
| Lean (bet the side BTC is on now) | 3903 | 82.7% | 80.3% | +0.024 | +0.013 to +0.035 | $+936.45 | PASSES |
| Edge (model beats the ask by 3c+) | 3223 | 21.0% | 19.3% | +0.018 | +0.006 to +0.029 | $+565.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 107 | 90.7% | 73.1% | +0.176 | +0.120 to +0.232 | $+188.13 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1266 vs market 0.1265 -> **market is sharper**

## 1:00 left (4254 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3136 | 49.4% | 46.0% | +0.034 | +0.023 to +0.044 | $+1061.86 | PASSES |
| Lean (bet the side BTC is on now) | 2570 | 87.1% | 81.4% | +0.057 | +0.044 to +0.070 | $+1464.47 | PASSES |
| Edge (model beats the ask by 3c+) | 3754 | 14.6% | 11.7% | +0.029 | +0.021 to +0.037 | $+1083.44 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0795 vs market 0.0874 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4456, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4455, bias $-3.69, sd $35.06 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5130 | 2613 | 55% | 57% |
| 60%-70% | 4645 | 2812 | 65% | 71% |
| 70%-80% | 3756 | 2522 | 75% | 83% |
| 80%-90% | 7421 | 3361 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4442 | 20783 | 0.154 | 0.1583 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4490 (4442 with decision logging, v16+)
- Markets with a signal: 1384
- Alerts attempted: 658 · delivered: 648 · delivery failed: 10
- Simulated fills (quote available, size not verified): 165
- Expired alerts: 483 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 547 markets, would have won 374, +508.07 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 249 markets, would have won 199, +685.94 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 26 markets, would have won 19, +31.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 601/648 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4636 · valid comparisons: 4246
- Missing/untrusted: 90 sampling gaps (>6s hole or <20 samples), 262 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.68, typical gap $7.88, worst $359.05
- Coinbase would have named the wrong winner: 98/4246 (2.3%)
- Rounds settling within $10 of the target: 438, wrong winner 92 (21%)
- Rounds settling within $25 of the target: 1087, wrong winner 98 (9%)
- Rounds settling within $50 of the target: 1953, wrong winner 98 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 647 (goal: 300)
- Simulated paper trades: 165 · no-trade (expired/unconfirmed): 482
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 70/165 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -166.92 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 658
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 288/647 | 359 | 0 | +300.26 |
| 10s | 267/647 | 380 | 0 | +249.04 |
| 20s | 228/647 | 419 | 0 | +65.93 |
| 30s | 165/647 | 482 | 0 | -166.92 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 422 · loops: 696192 · loops over 5s: 39 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
