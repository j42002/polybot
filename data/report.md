# polybot report

Updated 2026-12-29 22:29 UTC | 44905 checkpoints logged | 39813 graded | 9120 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9072 settled rounds observed · 1181 alerts (1149 delivered) · **297 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 178/8662 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 896
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1574 on 9072 rounds -> model sharper
3. **Simulated profit after fees:** -337.49 on 297 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.49 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 297 trades at the live 0.11 coefficient -362.72 · zero fee -177.94. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 589/1149 · 10s 516/1149 · 20s 403/1149 · 30s 297/1149
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 870 runs, stalls over 5s 92/1435237 loops, longest BTC price gap 1162.7s · checks with no market quote 4983/44633 (book fallback used 14479) · bad close samples 191 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 297/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 297/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 702/1148 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 297 tickets at every delay (right 123/297): 5s -432.43 · 10s -439.05 · 20s -425.15 · 30s -337.49. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7092 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7044 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+389.37 | NO EDGE |
| Lean (bet the side BTC is on now) | 7055 | 67.8% | 67.5% | +0.003 | -0.008 to +0.014 | $+204.14 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3472 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2251.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1378 | 64.1% | 50.7% | +0.133 | +0.109 to +0.158 | $+1837.95 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2101 -> **model is sharper**

## 3:30 left (7579 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7516 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1208.31 | PASSES |
| Lean (bet the side BTC is on now) | 7531 | 72.4% | 71.7% | +0.007 | -0.003 to +0.017 | $+547.96 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4259 | 38.3% | 33.4% | +0.050 | +0.037 to +0.062 | $+2108.88 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 861 | 62.6% | 50.9% | +0.117 | +0.086 to +0.149 | $+1009.03 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1891 -> **model is sharper**

## 3:00 left (7807 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7710 | 66.0% | 63.5% | +0.025 | +0.016 to +0.035 | $+1965.94 | PASSES |
| Lean (bet the side BTC is on now) | 7726 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+592.57 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4794 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1863.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1662 vs market 0.1687 -> **model is sharper**

## 2:00 left (8663 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8137 | 61.6% | 59.3% | +0.024 | +0.016 to +0.032 | $+1929.58 | PASSES |
| Lean (bet the side BTC is on now) | 8022 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1656.34 | PASSES |
| Edge (model beats the ask by 3c+) | 6455 | 22.6% | 20.1% | +0.025 | +0.016 to +0.033 | $+1582.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 257 | 90.3% | 72.1% | +0.182 | +0.145 to +0.219 | $+467.97 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1308 vs market 0.1314 -> **model is sharper**

## 1:00 left (8672 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6573 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2091.42 | PASSES |
| Lean (bet the side BTC is on now) | 5514 | 86.6% | 81.5% | +0.050 | +0.041 to +0.059 | $+2764.21 | PASSES |
| Edge (model beats the ask by 3c+) | 7638 | 14.7% | 12.0% | +0.028 | +0.022 to +0.034 | $+2122.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0904 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9086, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9084, bias $-1.38, sd $31.74 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9710 | 5001 | 55% | 57% |
| 60%-70% | 8810 | 5422 | 65% | 71% |
| 70%-80% | 7052 | 4864 | 75% | 83% |
| 80%-90% | 14230 | 6670 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9072 | 39633 | 0.1536 | 0.1574 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9120 (9072 with decision logging, v16+)
- Markets with a signal: 2540
- Alerts attempted: 1181 · delivered: 1149 · delivery failed: 32
- Simulated fills (quote available, size not verified): 297
- Expired alerts: 852 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1018 markets, would have won 708, +1024.83 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1094/1149 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9558 · valid comparisons: 8662
- Missing/untrusted: 191 sampling gaps (>6s hole or <20 samples), 667 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.65, typical gap $14.57, worst $559.71
- Coinbase would have named the wrong winner: 178/8662 (2.1%)
- Rounds settling within $10 of the target: 1125, wrong winner 167 (15%)
- Rounds settling within $25 of the target: 2689, wrong winner 174 (6%)
- Rounds settling within $50 of the target: 4626, wrong winner 174 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1148 (goal: 300)
- Simulated paper trades: 297 · no-trade (expired/unconfirmed): 851
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 123/297 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -337.49 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1181
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 589/1148 | 559 | 0 | +685.55 |
| 10s | 516/1148 | 632 | 0 | +492.19 |
| 20s | 403/1148 | 745 | 0 | +12.01 |
| 30s | 297/1148 | 851 | 0 | -337.49 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 870 · loops: 1435237 · loops over 5s: 92 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
