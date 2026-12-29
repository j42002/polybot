# polybot report

Updated 2026-12-29 19:37 UTC | 44748 checkpoints logged | 39708 graded | 9087 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9039 settled rounds observed · 1178 alerts (1146 delivered) · **295 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 178/8630 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 895
2. **Model vs market accuracy (Brier, lower is better):** model 0.1536 vs market 0.1573 on 9039 rounds -> model sharper
3. **Simulated profit after fees:** -334.85 on 295 trades of $10 · win rate 41% vs break-even 46%, 95% range per trade -2.49 to +0.22
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 295 trades at the live 0.11 coefficient -359.96 · zero fee -176.12. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 587/1146 · 10s 514/1146 · 20s 401/1146 · 30s 295/1146
5. **Max drawdown:** -390.57
6. **Loop health and missing data:** 867 runs, stalls over 5s 92/1430287 loops, longest BTC price gap 1162.7s · checks with no market quote 4928/44476 (book fallback used 14466) · bad close samples 191 · undelivered alerts 32 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 295/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 295/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 701/1145 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 295 tickets at every delay (right 122/295): 5s -433.74 · 10s -440.36 · 20s -422.51 · 30s -334.85. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 292, of which right 199/292. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7079 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7031 | 65.9% | 65.3% | +0.006 | -0.005 to +0.016 | $+403.96 | NO EDGE |
| Lean (bet the side BTC is on now) | 7042 | 67.9% | 67.5% | +0.003 | -0.008 to +0.014 | $+212.23 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3466 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2241.87 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1376 | 64.1% | 50.7% | +0.134 | +0.109 to +0.158 | $+1837.91 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2100 -> **model is sharper**

## 3:30 left (7565 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7502 | 65.9% | 64.3% | +0.017 | +0.007 to +0.026 | $+1245.15 | PASSES |
| Lean (bet the side BTC is on now) | 7517 | 72.4% | 71.7% | +0.007 | -0.002 to +0.017 | $+550.68 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4251 | 38.3% | 33.4% | +0.050 | +0.037 to +0.062 | $+2108.46 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 857 | 62.8% | 50.9% | +0.119 | +0.087 to +0.150 | $+1017.64 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1845 vs market 0.1890 -> **model is sharper**

## 3:00 left (7792 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7695 | 66.1% | 63.5% | +0.026 | +0.017 to +0.035 | $+1981.85 | PASSES |
| Lean (bet the side BTC is on now) | 7711 | 75.7% | 74.9% | +0.008 | -0.002 to +0.017 | $+581.07 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4790 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1860.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 277 | 85.9% | 72.2% | +0.137 | +0.096 to +0.178 | $+380.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1661 vs market 0.1686 -> **model is sharper**

## 2:00 left (8631 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8105 | 61.6% | 59.3% | +0.024 | +0.016 to +0.032 | $+1931.41 | PASSES |
| Lean (bet the side BTC is on now) | 7990 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1651.32 | PASSES |
| Edge (model beats the ask by 3c+) | 6431 | 22.6% | 20.1% | +0.025 | +0.016 to +0.033 | $+1581.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 255 | 90.2% | 72.1% | +0.181 | +0.144 to +0.218 | $+462.47 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1313 -> **model is sharper**

## 1:00 left (8641 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6549 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2086.02 | PASSES |
| Lean (bet the side BTC is on now) | 5490 | 86.6% | 81.6% | +0.050 | +0.042 to +0.059 | $+2770.74 | PASSES |
| Edge (model beats the ask by 3c+) | 7611 | 14.7% | 12.0% | +0.027 | +0.022 to +0.033 | $+2078.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0839 vs market 0.0899 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9053, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9051, bias $-1.39, sd $31.79 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9676 | 4981 | 55% | 57% |
| 60%-70% | 8782 | 5402 | 65% | 71% |
| 70%-80% | 7035 | 4849 | 75% | 83% |
| 80%-90% | 14204 | 6653 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9039 | 39528 | 0.1536 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9087 (9039 with decision logging, v16+)
- Markets with a signal: 2533
- Alerts attempted: 1178 · delivered: 1146 · delivery failed: 32
- Simulated fills (quote available, size not verified): 295
- Expired alerts: 851 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1013 markets, would have won 705, +1023.20 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 446 markets, would have won 359, +1213.81 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1091/1146 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9525 · valid comparisons: 8630
- Missing/untrusted: 191 sampling gaps (>6s hole or <20 samples), 666 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.60, worst $559.71
- Coinbase would have named the wrong winner: 178/8630 (2.1%)
- Rounds settling within $10 of the target: 1112, wrong winner 167 (15%)
- Rounds settling within $25 of the target: 2673, wrong winner 174 (7%)
- Rounds settling within $50 of the target: 4601, wrong winner 174 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1145 (goal: 300)
- Simulated paper trades: 295 · no-trade (expired/unconfirmed): 850
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 122/295 = 41% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -334.85 at $10 a trade · max drawdown: -390.57

## Ticket speed (measured, not assumed)

- Tickets: 1178
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 587/1145 | 558 | 0 | +684.24 |
| 10s | 514/1145 | 631 | 0 | +490.88 |
| 20s | 401/1145 | 744 | 0 | +14.65 |
| 30s | 295/1145 | 850 | 0 | -334.85 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 867 · loops: 1430287 · loops over 5s: 92 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
