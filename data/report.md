# polybot report

Updated 2026-12-31 21:11 UTC | 47414 checkpoints logged | 41764 graded | 9626 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9578 settled rounds observed · 1242 alerts (1207 delivered) · **310 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 184/9149 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 948
2. **Model vs market accuracy (Brier, lower is better):** model 0.1531 vs market 0.1569 on 9578 rounds -> model sharper
3. **Simulated profit after fees:** -346.10 on 310 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.44 to +0.20
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 310 trades at the live 0.11 coefficient -372.45 · zero fee -179.46. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 625/1207 · 10s 547/1207 · 20s 416/1207 · 30s 310/1207
5. **Max drawdown:** -394.23
6. **Loop health and missing data:** 919 runs, stalls over 5s 97/1516068 loops, longest BTC price gap 1162.7s · checks with no market quote 5536/47142 (book fallback used 15011) · bad close samples 200 · undelivered alerts 35 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 310/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 310/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 735/1206 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 310 tickets at every delay (right 129/310): 5s -437.75 · 10s -446.19 · 20s -433.99 · 30s -346.10. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 315, of which right 211/315. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7399 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7351 | 66.1% | 65.3% | +0.007 | -0.003 to +0.018 | $+530.98 | NO EDGE |
| Lean (bet the side BTC is on now) | 7362 | 68.0% | 67.6% | +0.004 | -0.006 to +0.015 | $+326.82 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3613 | 45.1% | 38.6% | +0.065 | +0.051 to +0.080 | $+2359.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1436 | 64.1% | 50.7% | +0.134 | +0.110 to +0.158 | $+1923.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (7914 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7850 | 65.7% | 64.2% | +0.015 | +0.006 to +0.025 | $+1212.96 | PASSES |
| Lean (bet the side BTC is on now) | 7865 | 72.5% | 71.7% | +0.008 | -0.002 to +0.017 | $+603.10 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4441 | 38.2% | 33.4% | +0.048 | +0.036 to +0.061 | $+2149.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 903 | 62.3% | 51.0% | +0.114 | +0.083 to +0.145 | $+1027.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1886 -> **model is sharper**

## 3:00 left (8162 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8062 | 65.9% | 63.5% | +0.024 | +0.015 to +0.033 | $+1920.85 | PASSES |
| Lean (bet the side BTC is on now) | 8076 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+654.08 | NO EDGE |
| Edge (model beats the ask by 3c+) | 5024 | 32.3% | 28.5% | +0.039 | +0.028 to +0.050 | $+1946.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 290 | 85.5% | 72.2% | +0.133 | +0.093 to +0.174 | $+386.44 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1685 -> **model is sharper**

## 2:00 left (9132 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8565 | 61.7% | 59.2% | +0.025 | +0.017 to +0.033 | $+2132.04 | PASSES |
| Lean (bet the side BTC is on now) | 8441 | 81.7% | 79.7% | +0.020 | +0.013 to +0.028 | $+1723.50 | PASSES |
| Edge (model beats the ask by 3c+) | 6813 | 22.5% | 20.1% | +0.025 | +0.017 to +0.033 | $+1677.76 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 90.8% | 72.1% | +0.186 | +0.151 to +0.221 | $+504.92 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1303 vs market 0.1310 -> **model is sharper**

## 1:00 left (9157 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6928 | 50.3% | 47.2% | +0.032 | +0.025 to +0.039 | $+2200.67 | PASSES |
| Lean (bet the side BTC is on now) | 5809 | 86.6% | 81.4% | +0.052 | +0.043 to +0.060 | $+2995.99 | PASSES |
| Edge (model beats the ask by 3c+) | 8068 | 14.7% | 11.9% | +0.028 | +0.022 to +0.034 | $+2253.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0902 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9592, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9590, bias $-1.37, sd $31.18 (set BASIS_SD near 31)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 10155 | 5246 | 55% | 57% |
| 60%-70% | 9192 | 5655 | 65% | 71% |
| 70%-80% | 7416 | 5116 | 75% | 83% |
| 80%-90% | 14990 | 7036 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9578 | 41584 | 0.1531 | 0.1569 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9626 (9578 with decision logging, v16+)
- Markets with a signal: 2659
- Alerts attempted: 1242 · delivered: 1207 · delivery failed: 35
- Simulated fills (quote available, size not verified): 310
- Expired alerts: 897 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1073 markets, would have won 748, +1086.59 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 455 markets, would have won 367, +1247.74 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1149/1207 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 10097 · valid comparisons: 9149
- Missing/untrusted: 200 sampling gaps (>6s hole or <20 samples), 710 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.60, typical gap $14.20, worst $559.71
- Coinbase would have named the wrong winner: 184/9149 (2.0%)
- Rounds settling within $10 of the target: 1191, wrong winner 173 (15%)
- Rounds settling within $25 of the target: 2835, wrong winner 180 (6%)
- Rounds settling within $50 of the target: 4897, wrong winner 180 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1206 (goal: 300)
- Simulated paper trades: 310 · no-trade (expired/unconfirmed): 896
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 129/310 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -346.10 at $10 a trade · max drawdown: -394.23

## Ticket speed (measured, not assumed)

- Tickets: 1242
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 68 ms (worst 614)
- Decision -> Discord accepted: median 1613 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 625/1206 | 581 | 0 | +666.44 |
| 10s | 547/1206 | 659 | 0 | +491.61 |
| 20s | 416/1206 | 790 | 0 | +3.17 |
| 30s | 310/1206 | 896 | 0 | -346.10 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 919 · loops: 1516068 · loops over 5s: 97 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
