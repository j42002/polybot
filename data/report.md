# polybot report

Updated 2026-12-22 05:09 UTC | 34949 checkpoints logged | 32136 graded | 7105 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7057 settled rounds observed · 951 alerts (932 delivered) · **244 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 146/6736 valid rounds (2.2%) where Coinbase points at the wrong winner · missing 691
2. **Model vs market accuracy (Brier, lower is better):** model 0.1540 vs market 0.1578 on 7057 rounds -> model sharper
3. **Simulated profit after fees:** -273.76 on 244 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.61 to +0.37
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 244 trades at the live 0.11 coefficient -294.65 · zero fee -141.52. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 464/932 · 10s 408/932 · 20s 342/932 · 30s 246/932
5. **Max drawdown:** -330.94
6. **Loop health and missing data:** 676 runs, stalls over 5s 66/1115214 loops, longest BTC price gap 1162.7s · checks with no market quote 2696/34677 (book fallback used 11988) · bad close samples 155 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 244/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 244/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 569/929 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 244 tickets at every delay (right 102/244): 5s -368.73 · 10s -375.59 · 20s -361.71 · 30s -273.76. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 218, of which right 147/218. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5923 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5877 | 65.9% | 65.4% | +0.005 | -0.007 to +0.016 | $+281.40 | NO EDGE |
| Lean (bet the side BTC is on now) | 5886 | 67.9% | 67.6% | +0.003 | -0.009 to +0.015 | $+176.24 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2915 | 44.9% | 38.3% | +0.066 | +0.050 to +0.082 | $+1918.85 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1142 | 63.6% | 50.6% | +0.129 | +0.102 to +0.157 | $+1478.77 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2038 vs market 0.2098 -> **model is sharper**

## 3:30 left (6267 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6207 | 65.8% | 64.4% | +0.014 | +0.003 to +0.025 | $+875.46 | PASSES |
| Lean (bet the side BTC is on now) | 6220 | 72.6% | 71.8% | +0.008 | -0.003 to +0.018 | $+479.03 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3551 | 37.6% | 32.9% | +0.046 | +0.033 to +0.060 | $+1650.24 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 686 | 62.8% | 51.0% | +0.118 | +0.083 to +0.153 | $+811.38 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1846 vs market 0.1885 -> **model is sharper**

## 3:00 left (6387 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6299 | 66.1% | 63.6% | +0.024 | +0.014 to +0.034 | $+1535.04 | PASSES |
| Lean (bet the side BTC is on now) | 6314 | 75.8% | 75.2% | +0.006 | -0.004 to +0.016 | $+364.40 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3988 | 31.9% | 28.2% | +0.038 | +0.026 to +0.050 | $+1506.07 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 228 | 84.2% | 72.3% | +0.119 | +0.072 to +0.167 | $+272.07 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1685 -> **model is sharper**

## 2:00 left (6817 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6377 | 62.1% | 59.5% | +0.026 | +0.017 to +0.035 | $+1653.21 | PASSES |
| Lean (bet the side BTC is on now) | 6292 | 82.2% | 80.0% | +0.023 | +0.014 to +0.032 | $+1433.88 | PASSES |
| Edge (model beats the ask by 3c+) | 5093 | 21.9% | 19.9% | +0.020 | +0.011 to +0.029 | $+1035.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 199 | 91.0% | 72.5% | +0.185 | +0.144 to +0.225 | $+367.21 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1290 vs market 0.1294 -> **model is sharper**

## 1:00 left (6742 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5063 | 49.7% | 46.6% | +0.032 | +0.023 to +0.040 | $+1597.60 | PASSES |
| Lean (bet the side BTC is on now) | 4225 | 86.6% | 81.6% | +0.050 | +0.040 to +0.060 | $+2112.45 | PASSES |
| Edge (model beats the ask by 3c+) | 5930 | 15.0% | 11.9% | +0.031 | +0.024 to +0.037 | $+1828.40 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0827 vs market 0.0898 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7071, bias $-0.01, sd $0.20 (set BASIS_SD near 0)
- spot at open: n=7069, bias $-1.45, sd $34.80 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7843 | 4014 | 55% | 57% |
| 60%-70% | 7157 | 4365 | 65% | 70% |
| 70%-80% | 5712 | 3900 | 75% | 83% |
| 80%-90% | 11413 | 5262 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7057 | 31956 | 0.154 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7105 (7057 with decision logging, v16+)
- Markets with a signal: 2063
- Alerts attempted: 951 · delivered: 932 · delivery failed: 19
- Simulated fills (quote available, size not verified): 246
- Expired alerts: 686 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 836 markets, would have won 574, +782.46 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 374 markets, would have won 299, +1003.77 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 5 markets, would have won 1, -14.63 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 41 markets, would have won 31, +51.61 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 880/932 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7427 · valid comparisons: 6736
- Missing/untrusted: 155 sampling gaps (>6s hole or <20 samples), 498 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.79, typical gap $16.44, worst $559.71
- Coinbase would have named the wrong winner: 146/6736 (2.2%)
- Rounds settling within $10 of the target: 799, wrong winner 135 (17%)
- Rounds settling within $25 of the target: 1964, wrong winner 142 (7%)
- Rounds settling within $50 of the target: 3432, wrong winner 142 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 928 (goal: 300)
- Simulated paper trades: 244 · no-trade (expired/unconfirmed): 684
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 102/244 = 42% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -273.76 at $10 a trade · max drawdown: -330.94

## Ticket speed (measured, not assumed)

- Tickets: 951
- Coinbase trade -> we received it: median 997 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1621 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 461/928 | 467 | 0 | +449.07 |
| 10s | 406/928 | 522 | 0 | +352.23 |
| 20s | 340/928 | 588 | 0 | +66.67 |
| 30s | 244/928 | 684 | 0 | -273.76 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 676 · loops: 1115214 · loops over 5s: 66 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
