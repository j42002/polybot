# polybot report

Updated 2026-12-17 05:46 UTC | 28687 checkpoints logged | 27366 graded | 5838 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 5790 settled rounds observed · 808 alerts (792 delivered) · **209 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 124/5527 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 527
2. **Model vs market accuracy (Brier, lower is better):** model 0.1548 vs market 0.1585 on 5790 rounds -> model sharper
3. **Simulated profit after fees:** -134.93 on 209 trades of $10 · win rate 44% vs break-even 45%, 95% range per trade -2.26 to +0.97
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 209 trades at the live 0.11 coefficient -152.94 · zero fee -20.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 393/792 · 10s 357/792 · 20s 303/792 · 30s 209/792
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 551 runs, stalls over 5s 54/909000 loops, longest BTC price gap 21.8s · checks with no market quote 1210/28415 (book fallback used 10812) · bad close samples 116 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 209/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 209/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 486/791 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 209 tickets at every delay (right 92/209): 5s -204.28 · 10s -210.45 · 20s -204.06 · 30s -134.93. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 184, of which right 128/184. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5224 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5184 | 66.0% | 65.7% | +0.003 | -0.009 to +0.015 | $+155.52 | NO EDGE |
| Lean (bet the side BTC is on now) | 5187 | 67.9% | 68.0% | -0.000 | -0.013 to +0.012 | $-10.25 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2557 | 44.2% | 37.8% | +0.064 | +0.047 to +0.081 | $+1643.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 967 | 64.0% | 50.6% | +0.134 | +0.104 to +0.164 | $+1294.36 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2095 -> **model is sharper**

## 3:30 left (5491 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5438 | 65.9% | 64.6% | +0.013 | +0.002 to +0.025 | $+724.63 | PASSES |
| Lean (bet the side BTC is on now) | 5444 | 72.6% | 72.0% | +0.006 | -0.006 to +0.017 | $+309.11 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3118 | 36.8% | 32.3% | +0.045 | +0.030 to +0.060 | $+1401.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 584 | 62.8% | 51.1% | +0.117 | +0.079 to +0.156 | $+686.16 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1881 -> **model is sharper**

## 3:00 left (5543 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5462 | 66.1% | 63.6% | +0.025 | +0.014 to +0.036 | $+1354.56 | PASSES |
| Lean (bet the side BTC is on now) | 5470 | 75.8% | 75.4% | +0.004 | -0.006 to +0.015 | $+243.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3481 | 31.7% | 27.8% | +0.039 | +0.026 to +0.052 | $+1369.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 200 | 84.0% | 72.1% | +0.119 | +0.067 to +0.170 | $+237.11 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1687 -> **model is sharper**

## 2:00 left (5580 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5203 | 62.0% | 59.8% | +0.022 | +0.012 to +0.032 | $+1142.61 | PASSES |
| Lean (bet the side BTC is on now) | 5118 | 82.5% | 80.3% | +0.022 | +0.012 to +0.032 | $+1113.52 | PASSES |
| Edge (model beats the ask by 3c+) | 4173 | 21.3% | 19.4% | +0.019 | +0.009 to +0.029 | $+788.51 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 147 | 92.5% | 72.9% | +0.197 | +0.153 to +0.240 | $+288.86 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1279 vs market 0.1280 -> **model is sharper**

## 1:00 left (5528 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4113 | 49.4% | 46.6% | +0.028 | +0.019 to +0.037 | $+1152.21 | PASSES |
| Lean (bet the side BTC is on now) | 3410 | 86.9% | 81.9% | +0.049 | +0.038 to +0.061 | $+1682.71 | PASSES |
| Edge (model beats the ask by 3c+) | 4872 | 14.7% | 11.7% | +0.030 | +0.023 to +0.037 | $+1458.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0812 vs market 0.0883 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=5804, bias $-0.01, sd $0.22 (set BASIS_SD near 0)
- spot at open: n=5803, bias $-2.77, sd $32.32 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 6686 | 3406 | 55% | 57% |
| 60%-70% | 6190 | 3716 | 65% | 70% |
| 70%-80% | 4900 | 3309 | 75% | 83% |
| 80%-90% | 9579 | 4358 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 5790 | 27186 | 0.1548 | 0.1585 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 5838 (5790 with decision logging, v16+)
- Markets with a signal: 1733
- Alerts attempted: 808 · delivered: 792 · delivery failed: 16
- Simulated fills (quote available, size not verified): 209
- Expired alerts: 583 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 711 markets, would have won 488, +687.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 299 markets, would have won 242, +835.91 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 3 markets, would have won 1, -6.49 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 31 markets, would have won 23, +38.47 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 741/792 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6054 · valid comparisons: 5527
- Missing/untrusted: 116 sampling gaps (>6s hole or <20 samples), 373 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.77, typical gap $7.29, worst $359.05
- Coinbase would have named the wrong winner: 124/5527 (2.2%)
- Rounds settling within $10 of the target: 621, wrong winner 118 (19%)
- Rounds settling within $25 of the target: 1521, wrong winner 124 (8%)
- Rounds settling within $50 of the target: 2694, wrong winner 124 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 791 (goal: 300)
- Simulated paper trades: 209 · no-trade (expired/unconfirmed): 582
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 92/209 = 44% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -134.93 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 808
- Coinbase trade -> we received it: median 988 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 385)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 393/791 | 398 | 0 | +597.58 |
| 10s | 357/791 | 434 | 0 | +502.49 |
| 20s | 303/791 | 488 | 0 | +227.19 |
| 30s | 209/791 | 582 | 0 | -134.93 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 551 · loops: 909000 · loops over 5s: 54 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
