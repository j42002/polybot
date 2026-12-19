# polybot report

Updated 2026-12-19 11:56 UTC | 31506 checkpoints logged | 29310 graded | 6407 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 6359 settled rounds observed · 848 alerts (832 delivered) · **219 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 127/6073 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 606
2. **Model vs market accuracy (Brier, lower is better):** model 0.1534 vs market 0.1571 on 6359 rounds -> model sharper
3. **Simulated profit after fees:** -215.38 on 219 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -2.55 to +0.58
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 219 trades at the live 0.11 coefficient -234.26 · zero fee -95.88. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 415/832 · 10s 373/832 · 20s 313/832 · 30s 219/832
5. **Max drawdown:** -263.51
6. **Loop health and missing data:** 608 runs, stalls over 5s 60/1003038 loops, longest BTC price gap 21.8s · checks with no market quote 2085/31234 (book fallback used 11109) · bad close samples 128 · undelivered alerts 16 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 219/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 219/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 511/831 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 219 tickets at every delay (right 93/219): 5s -283.40 · 10s -290.97 · 20s -284.51 · 30s -215.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 196, of which right 136/196. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (5460 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5420 | 66.0% | 65.7% | +0.003 | -0.009 to +0.016 | $+182.30 | NO EDGE |
| Lean (bet the side BTC is on now) | 5423 | 68.1% | 67.9% | +0.002 | -0.010 to +0.014 | $+125.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2672 | 44.1% | 37.9% | +0.062 | +0.045 to +0.078 | $+1644.74 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1023 | 63.5% | 50.6% | +0.129 | +0.101 to +0.158 | $+1324.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2032 vs market 0.2088 -> **model is sharper**

## 3:30 left (5771 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5718 | 65.8% | 64.6% | +0.013 | +0.002 to +0.024 | $+725.42 | PASSES |
| Lean (bet the side BTC is on now) | 5724 | 72.8% | 72.0% | +0.007 | -0.004 to +0.018 | $+416.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3266 | 36.9% | 32.5% | +0.044 | +0.030 to +0.059 | $+1446.49 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 616 | 63.0% | 51.0% | +0.119 | +0.082 to +0.156 | $+735.96 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1838 vs market 0.1874 -> **model is sharper**

## 3:00 left (5865 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5784 | 66.2% | 63.7% | +0.025 | +0.014 to +0.035 | $+1429.64 | PASSES |
| Lean (bet the side BTC is on now) | 5792 | 75.9% | 75.4% | +0.005 | -0.006 to +0.015 | $+286.77 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3682 | 31.6% | 27.9% | +0.038 | +0.025 to +0.050 | $+1390.97 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 213 | 84.0% | 72.3% | +0.117 | +0.068 to +0.167 | $+249.72 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1653 vs market 0.1680 -> **model is sharper**

## 2:00 left (6138 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5733 | 61.9% | 59.5% | +0.024 | +0.014 to +0.033 | $+1355.37 | PASSES |
| Lean (bet the side BTC is on now) | 5641 | 82.5% | 80.3% | +0.022 | +0.013 to +0.032 | $+1258.32 | PASSES |
| Edge (model beats the ask by 3c+) | 4597 | 21.4% | 19.4% | +0.019 | +0.010 to +0.029 | $+892.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 169 | 91.7% | 72.8% | +0.189 | +0.147 to +0.232 | $+320.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1274 vs market 0.1278 -> **model is sharper**

## 1:00 left (6076 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4532 | 49.2% | 46.3% | +0.029 | +0.020 to +0.038 | $+1316.11 | PASSES |
| Lean (bet the side BTC is on now) | 3762 | 86.9% | 81.9% | +0.050 | +0.039 to +0.061 | $+1881.94 | PASSES |
| Edge (model beats the ask by 3c+) | 5354 | 14.8% | 11.8% | +0.030 | +0.023 to +0.037 | $+1603.28 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0810 vs market 0.0881 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=6373, bias $-0.01, sd $0.21 (set BASIS_SD near 0)
- spot at open: n=6372, bias $-2.44, sd $31.74 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 7086 | 3636 | 55% | 57% |
| 60%-70% | 6550 | 3970 | 65% | 70% |
| 70%-80% | 5232 | 3553 | 75% | 83% |
| 80%-90% | 10431 | 4784 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 6359 | 29130 | 0.1534 | 0.1571 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 6407 (6359 with decision logging, v16+)
- Markets with a signal: 1843
- Alerts attempted: 848 · delivered: 832 · delivery failed: 16
- Simulated fills (quote available, size not verified): 219
- Expired alerts: 613 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 765 markets, would have won 527, +740.65 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 323 markets, would have won 257, +858.77 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 4 markets, would have won 1, -10.20 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 32 markets, would have won 24, +41.56 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 781/832 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 6679 · valid comparisons: 6073
- Missing/untrusted: 128 sampling gaps (>6s hole or <20 samples), 440 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-1.64, typical gap $7.01, worst $359.05
- Coinbase would have named the wrong winner: 127/6073 (2.1%)
- Rounds settling within $10 of the target: 684, wrong winner 121 (18%)
- Rounds settling within $25 of the target: 1683, wrong winner 127 (8%)
- Rounds settling within $50 of the target: 2987, wrong winner 127 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 831 (goal: 300)
- Simulated paper trades: 219 · no-trade (expired/unconfirmed): 612
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 93/219 = 42% vs break-even 44.8% (price paid + fee)
- Paper P&L after fees: -215.38 at $10 a trade · max drawdown: -263.51

## Ticket speed (measured, not assumed)

- Tickets: 848
- Coinbase trade -> we received it: median 994 ms (worst 12603)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 385)
- Decision -> Discord accepted: median 1622 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 415/831 | 416 | 0 | +545.27 |
| 10s | 373/831 | 458 | 0 | +456.90 |
| 20s | 313/831 | 518 | 0 | +146.74 |
| 30s | 219/831 | 612 | 0 | -215.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 608 · loops: 1003038 · loops over 5s: 60 (0.01%)
- Worst single loop: 10.9s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
