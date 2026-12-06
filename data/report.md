# polybot report

Updated 2026-12-06 22:09 UTC | 15321 checkpoints logged | 14721 graded | 3115 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 3067 settled rounds observed · 475 alerts (468 delivered) · **122 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 84/2959 valid rounds (2.8%) where Coinbase points at the wrong winner · missing 225
2. **Model vs market accuracy (Brier, lower is better):** model 0.1553 vs market 0.1589 on 3067 rounds -> model sharper
3. **Simulated profit after fees:** -163.64 on 122 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.39 to +0.70
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 122 trades at the live 0.11 coefficient -174.04 · zero fee -97.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 212/468 · 10s 199/468 · 20s 169/468 · 30s 122/468
5. **Max drawdown:** -236.98
6. **Loop health and missing data:** 290 runs, stalls over 5s 23/478427 loops, longest BTC price gap 21.8s · checks with no market quote 473/15049 (book fallback used 5953) · bad close samples 61 · undelivered alerts 7 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 122/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 122/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 279/465 delivered alerts (60%) vs average break-even 51% at the alert price.
- Same 122 tickets at every delay (right 51/122): 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 90, of which right 62/90. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (2810 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2798 | 66.9% | 65.4% | +0.015 | -0.002 to +0.032 | $+424.87 | NO EDGE |
| Lean (bet the side BTC is on now) | 2801 | 68.0% | 67.5% | +0.005 | -0.012 to +0.022 | $+134.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1446 | 45.7% | 39.0% | +0.067 | +0.044 to +0.090 | $+970.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 603 | 62.9% | 50.7% | +0.121 | +0.083 to +0.159 | $+730.37 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2042 vs market 0.2107 -> **model is sharper**

## 3:30 left (2971 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2950 | 65.8% | 64.3% | +0.015 | -0.000 to +0.031 | $+451.16 | NO EDGE |
| Lean (bet the side BTC is on now) | 2956 | 72.6% | 71.7% | +0.009 | -0.006 to +0.025 | $+274.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1732 | 38.0% | 33.5% | +0.045 | +0.025 to +0.065 | $+786.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 334 | 62.0% | 51.3% | +0.107 | +0.057 to +0.158 | $+357.60 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1840 vs market 0.1880 -> **model is sharper**

## 3:00 left (2996 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2961 | 67.2% | 64.0% | +0.032 | +0.018 to +0.047 | $+961.62 | PASSES |
| Lean (bet the side BTC is on now) | 2965 | 75.9% | 75.3% | +0.005 | -0.009 to +0.020 | $+159.35 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1918 | 32.0% | 28.5% | +0.035 | +0.017 to +0.052 | $+666.77 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 124 | 87.1% | 72.1% | +0.150 | +0.090 to +0.210 | $+185.96 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1648 vs market 0.1672 -> **model is sharper**

## 2:00 left (2993 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2784 | 60.7% | 59.2% | +0.015 | +0.002 to +0.029 | $+424.29 | PASSES |
| Lean (bet the side BTC is on now) | 2731 | 82.0% | 80.2% | +0.018 | +0.004 to +0.032 | $+493.45 | PASSES |
| Edge (model beats the ask by 3c+) | 2269 | 21.0% | 19.5% | +0.014 | +0.001 to +0.028 | $+327.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 79 | 88.6% | 72.6% | +0.160 | +0.089 to +0.231 | $+126.63 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1284 -> **market is sharper**

## 1:00 left (2951 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2174 | 49.4% | 46.2% | +0.032 | +0.019 to +0.045 | $+699.98 | PASSES |
| Lean (bet the side BTC is on now) | 1788 | 86.4% | 81.4% | +0.050 | +0.034 to +0.065 | $+887.25 | PASSES |
| Edge (model beats the ask by 3c+) | 2621 | 14.8% | 11.8% | +0.030 | +0.020 to +0.040 | $+789.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=3110, bias $-0.01, sd $0.29 (set BASIS_SD near 0)
- spot at open: n=3109, bias $-4.85, sd $38.57 (set BASIS_SD near 39)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 3590 | 1824 | 55% | 57% |
| 60%-70% | 3236 | 1955 | 65% | 71% |
| 70%-80% | 2656 | 1759 | 75% | 82% |
| 80%-90% | 5228 | 2323 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 3067 | 14541 | 0.1553 | 0.1589 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 3115 (3067 with decision logging, v16+)
- Markets with a signal: 1034
- Alerts attempted: 475 · delivered: 468 · delivery failed: 7
- Simulated fills (quote available, size not verified): 122
- Expired alerts: 346 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 405 markets, would have won 272, +320.94 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 208 markets, would have won 165, +563.18 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 2 markets, would have won 1, -5.55 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 19 markets, would have won 13, +14.66 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 429/468 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 3184 · valid comparisons: 2959
- Missing/untrusted: 61 sampling gaps (>6s hole or <20 samples), 156 not settled yet, 8 without a published settlement price
- Coinbase minus settlement: bias $-4.28, typical gap $8.65, worst $359.05
- Coinbase would have named the wrong winner: 84/2959 (2.8%)
- Rounds settling within $10 of the target: 318, wrong winner 78 (25%)
- Rounds settling within $25 of the target: 793, wrong winner 84 (11%)
- Rounds settling within $50 of the target: 1385, wrong winner 84 (6%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 465 (goal: 300)
- Simulated paper trades: 122 · no-trade (expired/unconfirmed): 343
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 51/122 = 42% vs break-even 45.4% (price paid + fee)
- Paper P&L after fees: -163.64 at $10 a trade · max drawdown: -236.98

## Ticket speed (measured, not assumed)

- Tickets: 475
- Coinbase trade -> we received it: median 990 ms (worst 11434)
- Coinbase request round trip: median 15 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 142)
- Price read -> decision made: median 73 ms (worst 278)
- Decision -> Discord accepted: median 1576 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.5s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 212/465 | 253 | 0 | +175.65 |
| 10s | 199/465 | 266 | 0 | +138.86 |
| 20s | 169/465 | 296 | 0 | +3.25 |
| 30s | 122/465 | 343 | 0 | -163.64 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 290 · loops: 478427 · loops over 5s: 23 (0.00%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
