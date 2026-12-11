# polybot report

Updated 2026-12-11 06:30 UTC | 20953 checkpoints logged | 20030 graded | 4261 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4213 settled rounds observed · 638 alerts (629 delivered) · **161 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/4027 valid rounds (2.4%) where Coinbase points at the wrong winner · missing 367
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1575 on 4213 rounds -> model sharper
3. **Simulated profit after fees:** -176.36 on 161 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.90 to +0.71
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 161 trades at the live 0.11 coefficient -190.21 · zero fee -88.84. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 282/629 · 10s 261/629 · 20s 223/629 · 30s 161/629
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 400 runs, stalls over 5s 37/659898 loops, longest BTC price gap 21.8s · checks with no market quote 809/20681 (book fallback used 7789) · bad close samples 85 · undelivered alerts 9 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 161/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 161/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 385/628 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 161 tickets at every delay (right 68/161): 5s -211.97 · 10s -219.76 · 20s -210.43 · 30s -176.36. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 121, of which right 85/121. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3808 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3770 | 66.2% | 65.4% | +0.007 | -0.007 to +0.022 | $+280.65 | NO EDGE |
| Lean (bet the side BTC is on now) | 3773 | 68.0% | 67.7% | +0.004 | -0.011 to +0.018 | $+139.16 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1921 | 45.1% | 38.1% | +0.070 | +0.050 to +0.090 | $+1345.41 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 761 | 63.5% | 50.6% | +0.129 | +0.095 to +0.162 | $+980.12 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2039 vs market 0.2110 -> **model is sharper**

## 3:30 left (4033 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3983 | 66.5% | 64.3% | +0.021 | +0.008 to +0.035 | $+842.98 | PASSES |
| Lean (bet the side BTC is on now) | 3989 | 72.9% | 71.7% | +0.012 | -0.002 to +0.025 | $+459.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2321 | 37.9% | 32.9% | +0.050 | +0.033 to +0.067 | $+1166.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 454 | 63.2% | 51.4% | +0.118 | +0.075 to +0.161 | $+537.69 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1826 vs market 0.1870 -> **model is sharper**

## 3:00 left (4067 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3998 | 67.1% | 63.6% | +0.035 | +0.022 to +0.047 | $+1381.21 | PASSES |
| Lean (bet the side BTC is on now) | 4002 | 76.3% | 75.3% | +0.009 | -0.003 to +0.022 | $+369.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2580 | 32.1% | 28.2% | +0.039 | +0.024 to +0.054 | $+1006.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 155 | 87.7% | 72.3% | +0.155 | +0.102 to +0.207 | $+239.90 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1637 vs market 0.1665 -> **model is sharper**

## 2:00 left (4086 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3778 | 61.6% | 59.4% | +0.023 | +0.011 to +0.034 | $+850.08 | PASSES |
| Lean (bet the side BTC is on now) | 3709 | 82.6% | 80.3% | +0.023 | +0.012 to +0.035 | $+856.42 | PASSES |
| Edge (model beats the ask by 3c+) | 3070 | 20.4% | 19.1% | +0.013 | +0.002 to +0.024 | $+398.13 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 99 | 89.9% | 73.0% | +0.169 | +0.109 to +0.229 | $+167.71 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1262 vs market 0.1251 -> **market is sharper**

## 1:00 left (4036 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2969 | 49.2% | 45.8% | +0.034 | +0.023 to +0.045 | $+1015.30 | PASSES |
| Lean (bet the side BTC is on now) | 2428 | 86.7% | 81.3% | +0.054 | +0.041 to +0.067 | $+1317.03 | PASSES |
| Edge (model beats the ask by 3c+) | 3559 | 14.5% | 11.7% | +0.029 | +0.020 to +0.037 | $+1022.50 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0800 vs market 0.0876 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4230, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4229, bias $-3.92, sd $35.66 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4917 | 2496 | 55% | 57% |
| 60%-70% | 4434 | 2687 | 65% | 71% |
| 70%-80% | 3588 | 2410 | 75% | 83% |
| 80%-90% | 7080 | 3179 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4213 | 19850 | 0.1535 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4261 (4213 with decision logging, v16+)
- Markets with a signal: 1338
- Alerts attempted: 638 · delivered: 629 · delivery failed: 9
- Simulated fills (quote available, size not verified): 161
- Expired alerts: 468 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 523 markets, would have won 358, +490.67 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 244 markets, would have won 195, +669.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 582/629 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4394 · valid comparisons: 4027
- Missing/untrusted: 85 sampling gaps (>6s hole or <20 samples), 246 not settled yet, 36 without a published settlement price
- Coinbase minus settlement: bias $-2.93, typical gap $7.99, worst $359.05
- Coinbase would have named the wrong winner: 96/4027 (2.4%)
- Rounds settling within $10 of the target: 415, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 1024, wrong winner 96 (9%)
- Rounds settling within $50 of the target: 1831, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 628 (goal: 300)
- Simulated paper trades: 161 · no-trade (expired/unconfirmed): 467
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 68/161 = 42% vs break-even 45.0% (price paid + fee)
- Paper P&L after fees: -176.36 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 638
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1610 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 282/628 | 346 | 0 | +294.08 |
| 10s | 261/628 | 367 | 0 | +242.86 |
| 20s | 223/628 | 405 | 0 | +49.27 |
| 30s | 161/628 | 467 | 0 | -176.36 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 400 · loops: 659898 · loops over 5s: 37 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
