# polybot report

Updated 2026-12-28 16:17 UTC | 43291 checkpoints logged | 38669 graded | 8790 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 8742 settled rounds observed · 1149 alerts (1121 delivered) · **286 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 172/8348 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 869
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1573 on 8742 rounds -> model sharper
3. **Simulated profit after fees:** -308.82 on 286 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.46 to +0.30
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 286 trades at the live 0.11 coefficient -333.16 · zero fee -154.95. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 570/1121 · 10s 498/1121 · 20s 390/1121 · 30s 286/1121
5. **Max drawdown:** -390.43
6. **Loop health and missing data:** 839 runs, stalls over 5s 86/1384106 loops, longest BTC price gap 1162.7s · checks with no market quote 4509/43019 (book fallback used 14191) · bad close samples 186 · undelivered alerts 28 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 286/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 286/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 688/1120 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 286 tickets at every delay (right 119/286): 5s -407.30 · 10s -413.92 · 20s -396.59 · 30s -308.82. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 284, of which right 194/284. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6938 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6891 | 66.0% | 65.4% | +0.006 | -0.005 to +0.017 | $+424.55 | NO EDGE |
| Lean (bet the side BTC is on now) | 6901 | 67.9% | 67.6% | +0.003 | -0.008 to +0.014 | $+217.90 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3394 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2218.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1348 | 64.1% | 50.8% | +0.133 | +0.108 to +0.158 | $+1791.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2100 -> **model is sharper**

## 3:30 left (7400 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7337 | 65.9% | 64.3% | +0.016 | +0.006 to +0.026 | $+1176.20 | PASSES |
| Lean (bet the side BTC is on now) | 7352 | 72.5% | 71.7% | +0.007 | -0.003 to +0.017 | $+533.43 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4160 | 38.2% | 33.3% | +0.049 | +0.036 to +0.062 | $+2037.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 835 | 62.5% | 50.9% | +0.117 | +0.085 to +0.149 | $+973.59 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7608 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7512 | 66.0% | 63.5% | +0.025 | +0.016 to +0.035 | $+1907.27 | PASSES |
| Lean (bet the side BTC is on now) | 7528 | 75.6% | 75.0% | +0.007 | -0.002 to +0.016 | $+515.80 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4684 | 32.2% | 28.4% | +0.038 | +0.027 to +0.049 | $+1772.68 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 271 | 85.6% | 72.1% | +0.135 | +0.093 to +0.177 | $+365.30 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1664 vs market 0.1687 -> **model is sharper**

## 2:00 left (8365 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7857 | 61.8% | 59.4% | +0.024 | +0.016 to +0.032 | $+1891.68 | PASSES |
| Lean (bet the side BTC is on now) | 7748 | 81.8% | 79.7% | +0.021 | +0.013 to +0.029 | $+1609.79 | PASSES |
| Edge (model beats the ask by 3c+) | 6218 | 22.4% | 20.1% | +0.023 | +0.015 to +0.031 | $+1427.62 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 246 | 89.8% | 72.1% | +0.177 | +0.139 to +0.215 | $+435.20 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1309 -> **model is sharper**

## 1:00 left (8358 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6334 | 50.4% | 47.3% | +0.031 | +0.024 to +0.039 | $+1972.87 | PASSES |
| Lean (bet the side BTC is on now) | 5311 | 86.7% | 81.7% | +0.051 | +0.042 to +0.059 | $+2687.98 | PASSES |
| Edge (model beats the ask by 3c+) | 7362 | 14.5% | 11.9% | +0.026 | +0.021 to +0.032 | $+1940.72 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0836 vs market 0.0891 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=8756, bias $-0.00, sd $0.18 (set BASIS_SD near 0)
- spot at open: n=8754, bias $-1.33, sd $32.21 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9436 | 4851 | 55% | 57% |
| 60%-70% | 8570 | 5264 | 65% | 71% |
| 70%-80% | 6865 | 4724 | 75% | 83% |
| 80%-90% | 13787 | 6443 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 8742 | 38489 | 0.1537 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 8790 (8742 with decision logging, v16+)
- Markets with a signal: 2473
- Alerts attempted: 1149 · delivered: 1121 · delivery failed: 28
- Simulated fills (quote available, size not verified): 286
- Expired alerts: 835 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 989 markets, would have won 683, +952.91 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 437 markets, would have won 350, +1173.96 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 57 markets, would have won 47, +105.27 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1066/1121 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9217 · valid comparisons: 8348
- Missing/untrusted: 186 sampling gaps (>6s hole or <20 samples), 645 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.61, typical gap $14.84, worst $559.71
- Coinbase would have named the wrong winner: 172/8348 (2.1%)
- Rounds settling within $10 of the target: 1060, wrong winner 161 (15%)
- Rounds settling within $25 of the target: 2562, wrong winner 168 (7%)
- Rounds settling within $50 of the target: 4427, wrong winner 168 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1120 (goal: 300)
- Simulated paper trades: 286 · no-trade (expired/unconfirmed): 834
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 119/286 = 42% vs break-even 45.6% (price paid + fee)
- Paper P&L after fees: -308.82 at $10 a trade · max drawdown: -390.43

## Ticket speed (measured, not assumed)

- Tickets: 1149
- Coinbase trade -> we received it: median 1002 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 570/1120 | 550 | 0 | +697.32 |
| 10s | 498/1120 | 622 | 0 | +512.04 |
| 20s | 390/1120 | 730 | 0 | +23.38 |
| 30s | 286/1120 | 834 | 0 | -308.82 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 839 · loops: 1384106 · loops over 5s: 86 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
