# polybot report

Updated 2026-12-25 12:07 UTC | 39168 checkpoints logged | 35768 graded | 7960 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7912 settled rounds observed · 1082 alerts (1058 delivered) · **270 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 156/7553 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 787
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1575 on 7912 rounds -> model sharper
3. **Simulated profit after fees:** -308.52 on 270 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.56 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 270 trades at the live 0.11 coefficient -331.50 · zero fee -163.15. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 525/1058 · 10s 459/1058 · 20s 368/1058 · 30s 270/1058
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 759 runs, stalls over 5s 78/1252130 loops, longest BTC price gap 1162.7s · checks with no market quote 3285/38896 (book fallback used 13535) · bad close samples 172 · undelivered alerts 24 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 270/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 270/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 650/1056 delivered alerts (62%) vs average break-even 50% at the alert price.
- Same 270 tickets at every delay (right 112/270): 5s -398.89 · 10s -405.27 · 20s -396.47 · 30s -308.52. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 255, of which right 174/255. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6541 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6495 | 66.0% | 65.3% | +0.007 | -0.005 to +0.018 | $+427.45 | NO EDGE |
| Lean (bet the side BTC is on now) | 6504 | 67.9% | 67.5% | +0.003 | -0.008 to +0.015 | $+225.63 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3217 | 45.3% | 38.6% | +0.067 | +0.052 to +0.082 | $+2156.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1280 | 64.1% | 50.7% | +0.133 | +0.108 to +0.159 | $+1706.81 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2037 vs market 0.2099 -> **model is sharper**

## 3:30 left (6937 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6876 | 66.0% | 64.3% | +0.017 | +0.007 to +0.027 | $+1173.44 | PASSES |
| Lean (bet the side BTC is on now) | 6889 | 72.6% | 71.8% | +0.008 | -0.002 to +0.018 | $+539.01 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3927 | 38.2% | 33.1% | +0.050 | +0.037 to +0.064 | $+1980.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 767 | 62.8% | 50.9% | +0.120 | +0.087 to +0.153 | $+919.19 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1884 -> **model is sharper**

## 3:00 left (7099 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7006 | 66.2% | 63.5% | +0.028 | +0.018 to +0.037 | $+1928.72 | PASSES |
| Lean (bet the side BTC is on now) | 7022 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+473.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4392 | 32.2% | 28.3% | +0.039 | +0.028 to +0.051 | $+1730.86 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 85.5% | 72.2% | +0.133 | +0.089 to +0.177 | $+339.17 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1682 -> **model is sharper**

## 2:00 left (7634 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7160 | 62.0% | 59.4% | +0.025 | +0.017 to +0.034 | $+1824.87 | PASSES |
| Lean (bet the side BTC is on now) | 7061 | 82.2% | 79.8% | +0.023 | +0.015 to +0.032 | $+1644.84 | PASSES |
| Edge (model beats the ask by 3c+) | 5694 | 22.1% | 20.0% | +0.021 | +0.013 to +0.030 | $+1209.90 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 214 | 90.7% | 72.4% | +0.183 | +0.143 to +0.222 | $+391.37 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1289 vs market 0.1296 -> **model is sharper**

## 1:00 left (7557 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5693 | 50.0% | 46.9% | +0.030 | +0.022 to +0.038 | $+1731.11 | PASSES |
| Lean (bet the side BTC is on now) | 4759 | 86.7% | 81.8% | +0.050 | +0.040 to +0.059 | $+2374.54 | PASSES |
| Edge (model beats the ask by 3c+) | 6649 | 14.8% | 11.9% | +0.029 | +0.023 to +0.035 | $+1939.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0893 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7926, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=7924, bias $-1.48, sd $33.50 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8738 | 4474 | 55% | 57% |
| 60%-70% | 7949 | 4865 | 65% | 71% |
| 70%-80% | 6329 | 4328 | 75% | 83% |
| 80%-90% | 12741 | 5888 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7912 | 35588 | 0.1536 | 0.1575 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7960 (7912 with decision logging, v16+)
- Markets with a signal: 2306
- Alerts attempted: 1082 · delivered: 1058 · delivery failed: 24
- Simulated fills (quote available, size not verified): 270
- Expired alerts: 788 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 924 markets, would have won 638, +892.20 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 403 markets, would have won 322, +1090.57 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 7 markets, would have won 3, -5.16 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 50 markets, would have won 40, +82.17 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1003/1058 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 8340 · valid comparisons: 7553
- Missing/untrusted: 172 sampling gaps (>6s hole or <20 samples), 577 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.82, typical gap $15.56, worst $559.71
- Coinbase would have named the wrong winner: 156/7553 (2.1%)
- Rounds settling within $10 of the target: 891, wrong winner 145 (16%)
- Rounds settling within $25 of the target: 2221, wrong winner 152 (7%)
- Rounds settling within $50 of the target: 3885, wrong winner 152 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1056 (goal: 300)
- Simulated paper trades: 270 · no-trade (expired/unconfirmed): 786
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 112/270 = 41% vs break-even 45.5% (price paid + fee)
- Paper P&L after fees: -308.52 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1082
- Coinbase trade -> we received it: median 1005 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 70 ms (worst 614)
- Decision -> Discord accepted: median 1618 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 525/1056 | 531 | 0 | +585.86 |
| 10s | 459/1056 | 597 | 0 | +429.77 |
| 20s | 368/1056 | 688 | 0 | +10.97 |
| 30s | 270/1056 | 786 | 0 | -308.52 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 759 · loops: 1252130 · loops over 5s: 78 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
