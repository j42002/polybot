# polybot report

Updated 2026-12-10 15:20 UTC | 20118 checkpoints logged | 19369 graded | 4099 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4051 settled rounds observed · 615 alerts (607 delivered) · **156 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3870 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 348
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1581 on 4051 rounds -> model sharper
3. **Simulated profit after fees:** -166.91 on 156 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.91 to +0.77
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 156 trades at the live 0.11 coefficient -180.33 · zero fee -82.10. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 272/607 · 10s 252/607 · 20s 215/607 · 30s 156/607
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 384 runs, stalls over 5s 33/633507 loops, longest BTC price gap 21.8s · checks with no market quote 636/19846 (book fallback used 7585) · bad close samples 80 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 156/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 156/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 372/606 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 156 tickets at every delay (right 66/156): 5s -205.97 · 10s -213.76 · 20s -201.08 · 30s -166.91. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3699 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3662 | 66.1% | 65.4% | +0.007 | -0.008 to +0.022 | $+260.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 3665 | 68.0% | 67.7% | +0.003 | -0.012 to +0.018 | $+115.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1865 | 44.8% | 38.2% | +0.066 | +0.046 to +0.086 | $+1231.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 741 | 63.2% | 50.6% | +0.126 | +0.092 to +0.160 | $+932.44 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2108 -> **model is sharper**

## 3:30 left (3913 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3865 | 66.4% | 64.3% | +0.021 | +0.007 to +0.035 | $+813.09 | PASSES |
| Lean (bet the side BTC is on now) | 3871 | 72.8% | 71.7% | +0.011 | -0.002 to +0.025 | $+431.64 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2253 | 38.0% | 32.9% | +0.051 | +0.034 to +0.068 | $+1150.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 435 | 63.4% | 51.4% | +0.120 | +0.076 to +0.164 | $+522.97 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1872 -> **model is sharper**

## 3:00 left (3937 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3870 | 66.9% | 63.6% | +0.033 | +0.020 to +0.046 | $+1283.35 | PASSES |
| Lean (bet the side BTC is on now) | 3874 | 76.1% | 75.4% | +0.008 | -0.005 to +0.020 | $+291.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2505 | 31.8% | 28.1% | +0.037 | +0.022 to +0.052 | $+931.83 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 154 | 87.7% | 72.4% | +0.153 | +0.100 to +0.206 | $+235.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1668 -> **model is sharper**

## 2:00 left (3938 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3638 | 61.5% | 59.3% | +0.022 | +0.010 to +0.034 | $+801.56 | PASSES |
| Lean (bet the side BTC is on now) | 3570 | 82.3% | 80.2% | +0.020 | +0.009 to +0.032 | $+728.18 | PASSES |
| Edge (model beats the ask by 3c+) | 2966 | 20.4% | 19.1% | +0.013 | +0.001 to +0.025 | $+383.69 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1259 -> **market is sharper**

## 1:00 left (3882 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2856 | 49.2% | 45.8% | +0.034 | +0.022 to +0.045 | $+961.23 | PASSES |
| Lean (bet the side BTC is on now) | 2338 | 86.6% | 81.2% | +0.054 | +0.040 to +0.067 | $+1259.31 | PASSES |
| Edge (model beats the ask by 3c+) | 3428 | 14.7% | 11.7% | +0.030 | +0.021 to +0.038 | $+1011.79 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0888 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4068, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4067, bias $-4.01, sd $36.11 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4779 | 2419 | 55% | 57% |
| 60%-70% | 4299 | 2597 | 65% | 71% |
| 70%-80% | 3470 | 2326 | 75% | 83% |
| 80%-90% | 6810 | 3046 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4051 | 19189 | 0.1542 | 0.1581 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4099 (4051 with decision logging, v16+)
- Markets with a signal: 1298
- Alerts attempted: 615 · delivered: 607 · delivery failed: 8
- Simulated fills (quote available, size not verified): 156
- Expired alerts: 451 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 513 markets, would have won 352, +483.77 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 237 markets, would have won 188, +637.38 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 560/607 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4218 · valid comparisons: 3870
- Missing/untrusted: 80 sampling gaps (>6s hole or <20 samples), 236 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.13, typical gap $8.07, worst $359.05
- Coinbase would have named the wrong winner: 96/3870 (2.5%)
- Rounds settling within $10 of the target: 402, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 989, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1762, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 606 (goal: 300)
- Simulated paper trades: 156 · no-trade (expired/unconfirmed): 450
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 66/156 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -166.91 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 615
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1607 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 272/606 | 334 | 0 | +277.13 |
| 10s | 252/606 | 354 | 0 | +215.58 |
| 20s | 215/606 | 391 | 0 | +31.36 |
| 30s | 156/606 | 450 | 0 | -166.91 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 384 · loops: 633507 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
