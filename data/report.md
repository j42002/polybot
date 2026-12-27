# polybot report

Updated 2026-12-27 16:29 UTC | 42038 checkpoints logged | 37876 graded | 8542 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8494 settled rounds observed · 1132 alerts (1104 delivered) · **284 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 167/8109 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 834
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1577 on 8494 rounds -> model sharper
3. **Simulated profit after fees:** -311.49 on 284 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.48 to +0.29
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 284 trades at the live 0.11 coefficient -335.65 · zero fee -158.76. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 559/1104 · 10s 489/1104 · 20s 386/1104 · 30s 284/1104
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 814 runs, stalls over 5s 84/1342861 loops, longest BTC price gap 1162.7s · checks with no market quote 4052/41766 (book fallback used 14074) · bad close samples 181 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 284/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 284/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 677/1103 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 284 tickets at every delay (right 118/284): 5s -409.99 · 10s -416.59 · 20s -399.26 · 30s -311.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 275, of which right 187/275. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6851 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6804 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+410.75 | NO EDGE |
| Lean (bet the side BTC is on now) | 6814 | 67.8% | 67.5% | +0.002 | -0.009 to +0.013 | $+154.88 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3358 | 45.2% | 38.6% | +0.066 | +0.051 to +0.081 | $+2210.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1332 | 64.0% | 50.8% | +0.133 | +0.108 to +0.158 | $+1768.72 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2104 -> **model is sharper**

## 3:30 left (7290 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7227 | 65.9% | 64.2% | +0.017 | +0.007 to +0.027 | $+1206.24 | PASSES |
| Lean (bet the side BTC is on now) | 7242 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+549.81 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4105 | 38.2% | 33.3% | +0.049 | +0.036 to +0.061 | $+1991.63 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 824 | 62.5% | 50.8% | +0.117 | +0.085 to +0.149 | $+964.04 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1848 vs market 0.1891 -> **model is sharper**

## 3:00 left (7481 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7388 | 66.0% | 63.4% | +0.026 | +0.017 to +0.035 | $+1910.30 | PASSES |
| Lean (bet the side BTC is on now) | 7404 | 75.6% | 74.9% | +0.007 | -0.002 to +0.016 | $+528.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4601 | 32.2% | 28.4% | +0.037 | +0.026 to +0.049 | $+1717.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 267 | 85.4% | 72.1% | +0.133 | +0.091 to +0.176 | $+355.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1667 vs market 0.1690 -> **model is sharper**

## 2:00 left (8139 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7648 | 61.9% | 59.4% | +0.024 | +0.016 to +0.033 | $+1865.12 | PASSES |
| Lean (bet the side BTC is on now) | 7544 | 81.7% | 79.7% | +0.020 | +0.012 to +0.028 | $+1520.16 | PASSES |
| Edge (model beats the ask by 3c+) | 6049 | 22.4% | 20.1% | +0.022 | +0.014 to +0.031 | $+1347.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 238 | 89.9% | 72.3% | +0.176 | +0.138 to +0.215 | $+419.76 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1310 -> **model is sharper**

## 1:00 left (8115 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6148 | 50.5% | 47.4% | +0.031 | +0.023 to +0.039 | $+1911.80 | PASSES |
| Lean (bet the side BTC is on now) | 5157 | 86.8% | 81.7% | +0.051 | +0.042 to +0.060 | $+2638.78 | PASSES |
| Edge (model beats the ask by 3c+) | 7144 | 14.6% | 11.9% | +0.027 | +0.021 to +0.033 | $+1923.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0834 vs market 0.0890 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8508, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8506, bias $-1.36, sd $32.54 (set BASIS_SD near 33)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9295 | 4765 | 55% | 57% |
| 60%-70% | 8426 | 5160 | 65% | 71% |
| 70%-80% | 6712 | 4613 | 75% | 83% |
| 80%-90% | 13432 | 6260 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8494 | 37696 | 0.1542 | 0.1577 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8542 (8494 with decision logging, v16+)
- Markets with a signal: 2436
- Alerts attempted: 1132 · delivered: 1104 · delivery failed: 28
- Simulated fills (quote available, size not verified): 284
- Expired alerts: 820 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 975 markets, would have won 672, +932.78 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 431 markets, would have won 345, +1162.68 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 55 markets, would have won 45, +98.21 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1049/1104 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8943 · valid comparisons: 8109
- Missing/untrusted: 181 sampling gaps (>6s hole or <20 samples), 615 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.67, typical gap $15.04, worst $559.71
- Coinbase would have named the wrong winner: 167/8109 (2.1%)
- Rounds settling within $10 of the target: 1020, wrong winner 156 (15%)
- Rounds settling within $25 of the target: 2473, wrong winner 163 (7%)
- Rounds settling within $50 of the target: 4276, wrong winner 163 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1103 (goal: 300)
- Simulated paper trades: 284 · no-trade (expired/unconfirmed): 819
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 118/284 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -311.49 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1132
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 559/1103 | 544 | 0 | +646.20 |
| 10s | 489/1103 | 614 | 0 | +456.75 |
| 20s | 386/1103 | 717 | 0 | -5.23 |
| 30s | 284/1103 | 819 | 0 | -311.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 814 · loops: 1342861 · loops over 5s: 84 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
