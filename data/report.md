# polybot report

Updated 2026-12-29 17:43 UTC | 44643 checkpoints logged | 39642 graded | 9066 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9018 settled rounds observed · 1177 alerts (1145 delivered) · **295 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 178/8610 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 893
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 9018 rounds -> model sharper
3. **Simulated profit after fees:** -334.85 on 295 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.49 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 295 trades at the live 0.11 coefficient -359.96 · zero fee -176.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 587/1145 · 10s 514/1145 · 20s 401/1145 · 30s 295/1145
5. **Max drawdown:** -390.57
6. **Loop health and missing data:** 865 runs, stalls over 5s 92/1426987 loops, longest BTC price gap 1162.7s · checks with no market quote 4890/44371 (book fallback used 14458) · bad close samples 191 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 295/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 295/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 700/1144 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 295 tickets at every delay (right 122/295): 5s -433.74 · 10s -440.36 · 20s -422.51 · 30s -334.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7072 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7024 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+393.93 | NO EDGE |
| Lean (bet the side BTC is on now) | 7035 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+213.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3464 | 45.1% | 38.6% | +0.064 | +0.050 to +0.079 | $+2230.43 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1374 | 64.0% | 50.8% | +0.133 | +0.108 to +0.158 | $+1826.47 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7554 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7491 | 65.9% | 64.3% | +0.016 | +0.007 to +0.026 | $+1235.74 | PASSES |
| Lean (bet the side BTC is on now) | 7506 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+553.26 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4244 | 38.3% | 33.4% | +0.050 | +0.037 to +0.062 | $+2103.53 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 856 | 62.7% | 50.9% | +0.118 | +0.087 to +0.150 | $+1012.58 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1889 -> **model is sharper**

## 3:00 left (7782 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7685 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1999.83 | PASSES |
| Lean (bet the side BTC is on now) | 7701 | 75.7% | 74.9% | +0.008 | -0.001 to +0.017 | $+590.54 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4785 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1851.42 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8612 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8086 | 61.6% | 59.3% | +0.024 | +0.016 to +0.031 | $+1905.46 | PASSES |
| Lean (bet the side BTC is on now) | 7972 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1643.11 | PASSES |
| Edge (model beats the ask by 3c+) | 6417 | 22.5% | 20.1% | +0.024 | +0.016 to +0.033 | $+1561.71 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 90.2% | 72.1% | +0.181 | +0.144 to +0.218 | $+462.47 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1312 -> **model is sharper**

## 1:00 left (8622 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6533 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2072.67 | PASSES |
| Lean (bet the side BTC is on now) | 5477 | 86.6% | 81.6% | +0.050 | +0.042 to +0.059 | $+2756.62 | PASSES |
| Edge (model beats the ask by 3c+) | 7595 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2072.20 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0840 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9032, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9030, bias $-1.39, sd $31.82 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9660 | 4971 | 55% | 57% |
| 60%-70% | 8763 | 5390 | 65% | 71% |
| 70%-80% | 7024 | 4840 | 75% | 83% |
| 80%-90% | 14184 | 6640 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9018 | 39462 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9066 (9018 with decision logging, v16+)
- Markets with a signal: 2530
- Alerts attempted: 1177 · delivered: 1145 · delivery failed: 32
- Simulated fills (quote available, size not verified): 295
- Expired alerts: 850 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1011 markets, would have won 703, +1012.57 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1090/1145 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9503 · valid comparisons: 8610
- Missing/untrusted: 191 sampling gaps (>6s hole or <20 samples), 664 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.62, worst $559.71
- Coinbase would have named the wrong winner: 178/8610 (2.1%)
- Rounds settling within $10 of the target: 1108, wrong winner 167 (15%)
- Rounds settling within $25 of the target: 2663, wrong winner 174 (7%)
- Rounds settling within $50 of the target: 4589, wrong winner 174 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1144 (goal: 300)
- Simulated paper trades: 295 · no-trade (expired/unconfirmed): 849
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 122/295 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -334.85 at $10 a trade · max drawdown: -390.57

## Ticket speed (measured, not assumed)

- Tickets: 1177
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1614 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 587/1144 | 557 | 0 | +684.24 |
| 10s | 514/1144 | 630 | 0 | +490.88 |
| 20s | 401/1144 | 743 | 0 | +14.65 |
| 30s | 295/1144 | 849 | 0 | -334.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 865 · loops: 1426987 · loops over 5s: 92 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
