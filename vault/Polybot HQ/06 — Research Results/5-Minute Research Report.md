---
polybot_auto: true
updated: 2026-12-30 05:09 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-30 05:09 UTC | 45273 checkpoints logged | 40096 graded | 9195 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 9147 settled rounds observed · 1191 alerts (1158 delivered) · **301 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 179/8734 valid rounds (2.0%) where Coinbase points at the wrong winner · missing 901
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 9147 rounds -> model sharper
3. **Simulated profit after fees:** -319.30 on 301 trades of $10 · win rate 42% vs break-even 46%, 95% range per trade -2.40 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 301 trades at the live 0.11 coefficient -344.84 · zero fee -157.73. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 595/1158 · 10s 521/1158 · 20s 407/1158 · 30s 301/1158
5. **Max drawdown:** -393.37
6. **Loop health and missing data:** 877 runs, stalls over 5s 94/1446779 loops, longest BTC price gap 1162.7s · checks with no market quote 5065/45001 (book fallback used 14534) · bad close samples 192 · undelivered alerts 33 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 301/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 301/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 708/1157 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 301 tickets at every delay (right 126/301): 5s -410.60 · 10s -417.22 · 20s -404.74 · 30s -319.30. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 294, of which right 200/294. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (7136 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7088 | 65.9% | 65.3% | +0.006 | -0.005 to +0.017 | $+432.42 | NO EDGE |
| Lean (bet the side BTC is on now) | 7099 | 67.9% | 67.6% | +0.003 | -0.007 to +0.014 | $+236.21 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3490 | 45.1% | 38.6% | +0.065 | +0.050 to +0.080 | $+2269.82 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1385 | 64.1% | 50.7% | +0.134 | +0.109 to +0.159 | $+1852.74 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2040 vs market 0.2099 -> **model is sharper**

## 3:30 left (7629 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7566 | 65.9% | 64.2% | +0.016 | +0.007 to +0.026 | $+1241.72 | PASSES |
| Lean (bet the side BTC is on now) | 7581 | 72.5% | 71.7% | +0.008 | -0.002 to +0.018 | $+593.41 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4285 | 38.3% | 33.4% | +0.049 | +0.037 to +0.062 | $+2109.96 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 868 | 62.6% | 50.9% | +0.117 | +0.085 to +0.148 | $+1013.80 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1844 vs market 0.1888 -> **model is sharper**

## 3:00 left (7857 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 7760 | 66.0% | 63.5% | +0.025 | +0.016 to +0.035 | $+1975.34 | PASSES |
| Lean (bet the side BTC is on now) | 7775 | 75.8% | 74.9% | +0.009 | -0.000 to +0.018 | $+671.53 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4825 | 32.4% | 28.4% | +0.039 | +0.028 to +0.050 | $+1884.89 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 278 | 86.0% | 72.2% | +0.138 | +0.097 to +0.178 | $+382.52 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1660 vs market 0.1685 -> **model is sharper**

## 2:00 left (8731 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 8200 | 61.6% | 59.3% | +0.023 | +0.016 to +0.031 | $+1919.38 | PASSES |
| Lean (bet the side BTC is on now) | 8083 | 81.8% | 79.7% | +0.021 | +0.013 to +0.029 | $+1687.70 | PASSES |
| Edge (model beats the ask by 3c+) | 6507 | 22.6% | 20.1% | +0.024 | +0.016 to +0.033 | $+1593.08 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 259 | 90.3% | 72.1% | +0.183 | +0.146 to +0.219 | $+473.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1306 vs market 0.1313 -> **model is sharper**

## 1:00 left (8743 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6619 | 50.3% | 47.2% | +0.032 | +0.024 to +0.039 | $+2088.63 | PASSES |
| Lean (bet the side BTC is on now) | 5551 | 86.5% | 81.5% | +0.050 | +0.041 to +0.059 | $+2788.56 | PASSES |
| Edge (model beats the ask by 3c+) | 7704 | 14.8% | 12.0% | +0.028 | +0.022 to +0.034 | $+2155.00 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0843 vs market 0.0905 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=9161, bias $-0.00, sd $0.17 (set BASIS_SD near 0)
- spot at open: n=9159, bias $-1.37, sd $31.64 (set BASIS_SD near 32)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 9779 | 5039 | 55% | 57% |
| 60%-70% | 8869 | 5454 | 65% | 71% |
| 70%-80% | 7090 | 4891 | 75% | 83% |
| 80%-90% | 14347 | 6721 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 9147 | 39916 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 9195 (9147 with decision logging, v16+)
- Markets with a signal: 2557
- Alerts attempted: 1191 · delivered: 1158 · delivery failed: 33
- Simulated fills (quote available, size not verified): 301
- Expired alerts: 857 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 1024 markets, would have won 713, +1037.27 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 447 markets, would have won 359, +1210.10 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 9 markets, would have won 4, -6.72 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 60 markets, would have won 50, +116.49 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 1103/1158 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 9635 · valid comparisons: 8734
- Missing/untrusted: 192 sampling gaps (>6s hole or <20 samples), 671 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.64, typical gap $14.52, worst $559.71
- Coinbase would have named the wrong winner: 179/8734 (2.0%)
- Rounds settling within $10 of the target: 1138, wrong winner 168 (15%)
- Rounds settling within $25 of the target: 2713, wrong winner 175 (6%)
- Rounds settling within $50 of the target: 4661, wrong winner 175 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 1157 (goal: 300)
- Simulated paper trades: 301 · no-trade (expired/unconfirmed): 856
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 126/301 = 42% vs break-even 45.7% (price paid + fee)
- Paper P&L after fees: -319.30 at $10 a trade · max drawdown: -393.37

## Ticket speed (measured, not assumed)

- Tickets: 1191
- Coinbase trade -> we received it: median 1003 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1615 ms (worst 10698)
- Time left on the timer when sent: median 236s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 595/1157 | 562 | 0 | +703.20 |
| 10s | 521/1157 | 636 | 0 | +503.55 |
| 20s | 407/1157 | 750 | 0 | +32.42 |
| 30s | 301/1157 | 856 | 0 | -319.30 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 877 · loops: 1446779 · loops over 5s: 94 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: decide
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
