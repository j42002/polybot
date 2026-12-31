# polybot report

Updated 2026-12-31 03:04 UTC | 46476 checkpoints logged | 41064 graded | 9437 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9389 settled rounds observed · 1224 alerts (1189 delivered) · **308 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 182/8968 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 920
2. **Model vs market accuracy (Brier, lower is better):** model 0.1533 vs market 0.1570 on 9389 rounds -> model sharper
3. **Simulated profit after fees:** -325.27 on 308 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.38 to +0.27
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 308 trades at the live 0.11 coefficient -351.49 · zero fee -159.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 616/1189 · 10s 539/1189 · 20s 414/1189 · 30s 308/1189
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 900 runs, stalls over 5s 96/1484720 loops, longest BTC price gap 1162.7s · checks with no market quote 5299/46204 (book fallback used 14848) · bad close samples 196 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 308/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 308/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 727/1188 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 308 tickets at every delay (right 129/308): 5s -416.92 · 10s -425.40 · 20s -413.16 · 30s -325.27. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 308, of which right 208/308. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7297 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7249 | 66.1% | 65.3% | +0.007 | -0.003 to +0.018 | $+522.74 | NO EDGE |
| Lean (bet the side BTC is on now) | 7260 | 68.0% | 67.6% | +0.005 | -0.006 to +0.015 | $+326.98 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3568 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2322.22 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1414 | 64.1% | 50.7% | +0.134 | +0.110 to +0.159 | $+1900.06 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2035 vs market 0.2095 -> **model is sharper**

## 3:30 left (7797 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7733 | 65.8% | 64.2% | +0.015 | +0.006 to +0.025 | $+1192.06 | PASSES |
| Lean (bet the side BTC is on now) | 7748 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+626.30 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4382 | 38.2% | 33.4% | +0.048 | +0.035 to +0.060 | $+2100.39 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 893 | 62.5% | 51.0% | +0.115 | +0.084 to +0.146 | $+1027.57 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1883 -> **model is sharper**

## 3:00 left (8036 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7936 | 65.9% | 63.4% | +0.025 | +0.016 to +0.034 | $+1953.51 | PASSES |
| Lean (bet the side BTC is on now) | 7950 | 75.7% | 74.9% | +0.009 | -0.000 to +0.018 | $+678.32 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4941 | 32.3% | 28.5% | +0.039 | +0.028 to +0.050 | $+1908.16 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 284 | 85.9% | 72.2% | +0.137 | +0.097 to +0.178 | $+389.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1659 vs market 0.1683 -> **model is sharper**

## 2:00 left (8958 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8406 | 61.5% | 59.2% | +0.023 | +0.016 to +0.031 | $+1960.54 | PASSES |
| Lean (bet the side BTC is on now) | 8283 | 81.7% | 79.6% | +0.021 | +0.013 to +0.029 | $+1709.83 | PASSES |
| Edge (model beats the ask by 3c+) | 6682 | 22.6% | 20.1% | +0.024 | +0.016 to +0.032 | $+1635.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 265 | 90.6% | 72.1% | +0.185 | +0.149 to +0.220 | $+489.05 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1305 vs market 0.1313 -> **model is sharper**

## 1:00 left (8976 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6788 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2164.95 | PASSES |
| Lean (bet the side BTC is on now) | 5691 | 86.5% | 81.4% | +0.051 | +0.042 to +0.060 | $+2904.13 | PASSES |
| Edge (model beats the ask by 3c+) | 7906 | 14.7% | 11.9% | +0.028 | +0.023 to +0.034 | $+2233.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0906 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9403, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9401, bias $-1.31, sd $31.39 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10007 | 5159 | 55% | 57% |
| 60%-70% | 9068 | 5574 | 65% | 71% |
| 70%-80% | 7276 | 5023 | 75% | 83% |
| 80%-90% | 14702 | 6890 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9389 | 40884 | 0.1533 | 0.157 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9437 (9389 with decision logging, v16+)
- Markets with a signal: 2617
- Alerts attempted: 1224 · delivered: 1189 · delivery failed: 35
- Simulated fills (quote available, size not verified): 308
- Expired alerts: 881 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1051 markets, would have won 731, +1054.79 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 451 markets, would have won 363, +1228.86 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1131/1189 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9888 · valid comparisons: 8968
- Missing/untrusted: 196 sampling gaps (>6s hole or <20 samples), 686 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.33, worst $559.71
- Coinbase would have named the wrong winner: 182/8968 (2.0%)
- Rounds settling within $10 of the target: 1168, wrong winner 171 (15%)
- Rounds settling within $25 of the target: 2786, wrong winner 178 (6%)
- Rounds settling within $50 of the target: 4792, wrong winner 178 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1188 (goal: 300)
- Simulated paper trades: 308 · no-trade (expired/unconfirmed): 880
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/308 = 42% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -325.27 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1224
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 616/1188 | 572 | 0 | +699.43 |
| 10s | 539/1188 | 649 | 0 | +514.22 |
| 20s | 414/1188 | 774 | 0 | +24.00 |
| 30s | 308/1188 | 880 | 0 | -325.27 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 900 · loops: 1484720 · loops over 5s: 96 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
