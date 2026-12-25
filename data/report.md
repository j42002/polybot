# polybot report

Updated 2026-12-25 11:10 UTC | 39117 checkpoints logged | 35720 graded | 7950 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7902 settled rounds observed · 1079 alerts (1055 delivered) · **270 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7544 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 785
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 7902 rounds -> model sharper
3. **Simulated profit after fees:** -308.52 on 270 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.56 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 270 trades at the live 0.11 coefficient -331.50 · zero fee -163.15. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 524/1055 · 10s 458/1055 · 20s 368/1055 · 30s 270/1055
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 758 runs, stalls over 5s 78/1250480 loops, longest BTC price gap 1162.7s · checks with no market quote 3284/38845 (book fallback used 13511) · bad close samples 172 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 270/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 270/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 648/1054 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 270 tickets at every delay (right 112/270): 5s -398.89 · 10s -405.27 · 20s -396.47 · 30s -308.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 254, of which right 173/254. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6532 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6486 | 66.0% | 65.3% | +0.006 | -0.005 to +0.018 | $+419.25 | NO EDGE |
| Lean (bet the side BTC is on now) | 6495 | 67.9% | 67.5% | +0.003 | -0.008 to +0.015 | $+220.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3212 | 45.3% | 38.6% | +0.067 | +0.051 to +0.082 | $+2143.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1278 | 64.0% | 50.7% | +0.133 | +0.107 to +0.159 | $+1698.28 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2099 -> **model is sharper**

## 3:30 left (6927 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6866 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1154.94 | PASSES |
| Lean (bet the side BTC is on now) | 6879 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+520.51 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3922 | 38.2% | 33.1% | +0.050 | +0.037 to +0.064 | $+1979.54 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 766 | 62.8% | 50.8% | +0.120 | +0.086 to +0.153 | $+916.20 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1839 vs market 0.1885 -> **model is sharper**

## 3:00 left (7089 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6996 | 66.2% | 63.5% | +0.028 | +0.018 to +0.037 | $+1930.67 | PASSES |
| Lean (bet the side BTC is on now) | 7012 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+466.49 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4387 | 32.2% | 28.3% | +0.039 | +0.028 to +0.051 | $+1722.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1683 -> **model is sharper**

## 2:00 left (7624 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7151 | 62.0% | 59.4% | +0.026 | +0.017 to +0.034 | $+1825.48 | PASSES |
| Lean (bet the side BTC is on now) | 7052 | 82.2% | 79.8% | +0.023 | +0.015 to +0.032 | $+1649.53 | PASSES |
| Edge (model beats the ask by 3c+) | 5687 | 22.1% | 20.0% | +0.021 | +0.013 to +0.030 | $+1209.45 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 90.7% | 72.4% | +0.183 | +0.143 to +0.222 | $+391.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1296 -> **model is sharper**

## 1:00 left (7548 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5685 | 50.0% | 46.9% | +0.030 | +0.022 to +0.038 | $+1726.34 | PASSES |
| Lean (bet the side BTC is on now) | 4754 | 86.7% | 81.7% | +0.050 | +0.040 to +0.059 | $+2366.72 | PASSES |
| Edge (model beats the ask by 3c+) | 6640 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1938.73 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0830 vs market 0.0894 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7916, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7914, bias $-1.49, sd $33.52 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8725 | 4469 | 55% | 57% |
| 60%-70% | 7938 | 4859 | 65% | 71% |
| 70%-80% | 6325 | 4324 | 75% | 83% |
| 80%-90% | 12721 | 5880 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7902 | 35540 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7950 (7902 with decision logging, v16+)
- Markets with a signal: 2303
- Alerts attempted: 1079 · delivered: 1055 · delivery failed: 24
- Simulated fills (quote available, size not verified): 270
- Expired alerts: 785 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 924 markets, would have won 638, +892.20 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 403 markets, would have won 322, +1090.57 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 49 markets, would have won 39, +79.18 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1000/1055 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8329 · valid comparisons: 7544
- Missing/untrusted: 172 sampling gaps (>6s hole or <20 samples), 575 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.81, typical gap $15.57, worst $559.71
- Coinbase would have named the wrong winner: 156/7544 (2.1%)
- Rounds settling within $10 of the target: 890, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2219, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3881, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1054 (goal: 300)
- Simulated paper trades: 270 · no-trade (expired/unconfirmed): 784
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 112/270 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -308.52 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1079
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 524/1054 | 530 | 0 | +579.30 |
| 10s | 458/1054 | 596 | 0 | +423.21 |
| 20s | 368/1054 | 686 | 0 | +10.97 |
| 30s | 270/1054 | 784 | 0 | -308.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 758 · loops: 1250480 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
