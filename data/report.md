# polybot report

Updated 2026-12-30 08:00 UTC | 45429 checkpoints logged | 40204 graded | 9226 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9178 settled rounds observed · 1192 alerts (1159 delivered) · **302 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 180/8764 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 904
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1572 on 9178 rounds -> model sharper
3. **Simulated profit after fees:** -309.38 on 302 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.36 to +0.32
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 302 trades at the live 0.11 coefficient -334.99 · zero fee -147.32. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 596/1159 · 10s 522/1159 · 20s 408/1159 · 30s 302/1159
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 880 runs, stalls over 5s 94/1451729 loops, longest BTC price gap 1162.7s · checks with no market quote 5116/45157 (book fallback used 14574) · bad close samples 193 · undelivered alerts 33 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 302/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 302/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 709/1158 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 302 tickets at every delay (right 127/302): 5s -398.90 · 10s -405.52 · 20s -393.04 · 30s -309.38. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 294, of which right 200/294. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7152 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7104 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+432.06 | NO EDGE |
| Lean (bet the side BTC is on now) | 7115 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+226.15 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3495 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2261.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1385 | 64.1% | 50.7% | +0.134 | +0.109 to +0.159 | $+1852.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7645 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7582 | 65.9% | 64.2% | +0.017 | +0.007 to +0.026 | $+1258.70 | PASSES |
| Lean (bet the side BTC is on now) | 7597 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+609.61 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4295 | 38.3% | 33.4% | +0.049 | +0.037 to +0.062 | $+2119.60 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 871 | 62.6% | 50.9% | +0.117 | +0.086 to +0.148 | $+1017.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1843 vs market 0.1887 -> **model is sharper**

## 3:00 left (7875 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7778 | 66.0% | 63.5% | +0.026 | +0.017 to +0.035 | $+1998.84 | PASSES |
| Lean (bet the side BTC is on now) | 7792 | 75.8% | 74.9% | +0.009 | -0.000 to +0.018 | $+670.85 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4835 | 32.3% | 28.4% | +0.039 | +0.028 to +0.050 | $+1877.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 278 | 86.0% | 72.2% | +0.138 | +0.097 to +0.178 | $+382.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1684 -> **model is sharper**

## 2:00 left (8759 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8228 | 61.6% | 59.3% | +0.023 | +0.015 to +0.031 | $+1916.00 | PASSES |
| Lean (bet the side BTC is on now) | 8109 | 81.7% | 79.7% | +0.021 | +0.013 to +0.029 | $+1670.89 | PASSES |
| Edge (model beats the ask by 3c+) | 6530 | 22.6% | 20.1% | +0.024 | +0.016 to +0.033 | $+1596.23 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 90.3% | 72.1% | +0.183 | +0.146 to +0.219 | $+473.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1307 vs market 0.1313 -> **model is sharper**

## 1:00 left (8773 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6640 | 50.4% | 47.2% | +0.032 | +0.025 to +0.039 | $+2120.86 | PASSES |
| Lean (bet the side BTC is on now) | 5568 | 86.5% | 81.5% | +0.050 | +0.042 to +0.059 | $+2803.67 | PASSES |
| Edge (model beats the ask by 3c+) | 7730 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2169.25 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0842 vs market 0.0906 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9192, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9190, bias $-1.36, sd $31.60 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9802 | 5050 | 55% | 57% |
| 60%-70% | 8887 | 5469 | 65% | 71% |
| 70%-80% | 7113 | 4906 | 75% | 83% |
| 80%-90% | 14391 | 6742 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9178 | 40024 | 0.1535 | 0.1572 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9226 (9178 with decision logging, v16+)
- Markets with a signal: 2560
- Alerts attempted: 1192 · delivered: 1159 · delivery failed: 33
- Simulated fills (quote available, size not verified): 302
- Expired alerts: 857 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1026 markets, would have won 714, +1035.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1104/1159 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9668 · valid comparisons: 8764
- Missing/untrusted: 193 sampling gaps (>6s hole or <20 samples), 673 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.63, typical gap $14.49, worst $559.71
- Coinbase would have named the wrong winner: 180/8764 (2.1%)
- Rounds settling within $10 of the target: 1144, wrong winner 169 (15%)
- Rounds settling within $25 of the target: 2721, wrong winner 176 (6%)
- Rounds settling within $50 of the target: 4679, wrong winner 176 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1158 (goal: 300)
- Simulated paper trades: 302 · no-trade (expired/unconfirmed): 856
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 127/302 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -309.38 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1192
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1616 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 596/1158 | 562 | 0 | +714.90 |
| 10s | 522/1158 | 636 | 0 | +515.25 |
| 20s | 408/1158 | 750 | 0 | +44.12 |
| 30s | 302/1158 | 856 | 0 | -309.38 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 880 · loops: 1451729 · loops over 5s: 94 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
