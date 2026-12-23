---
polybot_auto: true
updated: 2026-12-23 18:15 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-23 18:14 UTC | 36980 checkpoints logged | 33723 graded | 7514 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 7466 settled rounds observed · 995 alerts (976 delivered) · **254 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 149/7130 valid rounds (2.1%) where Coinbase points at the wrong winner · missing 726
2. **Model vs market accuracy (Brier, lower is better):** model 0.1535 vs market 0.1573 on 7466 rounds -> model sharper
3. **Simulated profit after fees:** -300.44 on 254 trades of $10 · win rate 41% vs break-even 45%, 95% range per trade -2.64 to +0.28
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 254 trades at the live 0.11 coefficient -322.23 · zero fee -162.64. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 487/976 · 10s 424/976 · 20s 351/976 · 30s 254/976
5. **Max drawdown:** -374.55
6. **Loop health and missing data:** 715 runs, stalls over 5s 68/1179559 loops, longest BTC price gap 1162.7s · checks with no market quote 3144/36708 (book fallback used 12551) · bad close samples 163 · undelivered alerts 19 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 254/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 254/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 596/975 delivered alerts (61%) vs average break-even 50% at the alert price.
- Same 254 tickets at every delay (right 105/254): 5s -400.49 · 10s -406.89 · 20s -388.39 · 30s -300.44. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 233, of which right 158/233. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (6160 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6114 | 66.0% | 65.4% | +0.006 | -0.006 to +0.017 | $+360.59 | NO EDGE |
| Lean (bet the side BTC is on now) | 6123 | 67.9% | 67.6% | +0.003 | -0.009 to +0.014 | $+175.39 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3020 | 45.0% | 38.5% | +0.066 | +0.050 to +0.082 | $+1987.17 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 1193 | 63.5% | 50.7% | +0.127 | +0.101 to +0.154 | $+1520.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2036 vs market 0.2096 -> **model is sharper**

## 3:30 left (6533 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6472 | 65.8% | 64.3% | +0.015 | +0.005 to +0.026 | $+991.11 | PASSES |
| Lean (bet the side BTC is on now) | 6485 | 72.6% | 71.8% | +0.007 | -0.003 to +0.018 | $+477.46 | NO EDGE |
| Edge (model beats the ask by 3c+) | 3692 | 37.9% | 33.0% | +0.049 | +0.035 to +0.062 | $+1800.84 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 714 | 63.0% | 50.9% | +0.121 | +0.087 to +0.156 | $+864.93 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1841 vs market 0.1885 -> **model is sharper**

## 3:00 left (6685 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6594 | 66.2% | 63.6% | +0.026 | +0.017 to +0.036 | $+1741.88 | PASSES |
| Lean (bet the side BTC is on now) | 6610 | 75.7% | 75.1% | +0.007 | -0.003 to +0.016 | $+431.05 | NO EDGE |
| Edge (model beats the ask by 3c+) | 4156 | 32.1% | 28.3% | +0.038 | +0.026 to +0.050 | $+1589.19 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 243 | 85.2% | 72.2% | +0.129 | +0.084 to +0.174 | $+314.56 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1658 vs market 0.1681 -> **model is sharper**

## 2:00 left (7210 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 6755 | 62.0% | 59.5% | +0.026 | +0.017 to +0.034 | $+1744.57 | PASSES |
| Lean (bet the side BTC is on now) | 6663 | 82.2% | 79.9% | +0.023 | +0.015 to +0.032 | $+1560.76 | PASSES |
| Edge (model beats the ask by 3c+) | 5383 | 22.0% | 19.9% | +0.020 | +0.012 to +0.029 | $+1102.57 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 208 | 91.3% | 72.5% | +0.189 | +0.150 to +0.228 | $+393.00 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1288 vs market 0.1294 -> **model is sharper**

## 1:00 left (7135 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 5367 | 49.9% | 46.8% | +0.031 | +0.023 to +0.039 | $+1659.04 | PASSES |
| Lean (bet the side BTC is on now) | 4487 | 86.7% | 81.6% | +0.051 | +0.041 to +0.061 | $+2289.19 | PASSES |
| Edge (model beats the ask by 3c+) | 6270 | 14.9% | 12.0% | +0.029 | +0.023 to +0.036 | $+1833.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0829 vs market 0.0892 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=7480, bias $-0.00, sd $0.19 (set BASIS_SD near 0)
- spot at open: n=7478, bias $-1.46, sd $34.14 (set BASIS_SD near 34)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 8210 | 4210 | 55% | 57% |
| 60%-70% | 7492 | 4588 | 65% | 71% |
| 70%-80% | 5989 | 4098 | 75% | 83% |
| 80%-90% | 12021 | 5554 | 87% | 96% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 7466 | 33543 | 0.1535 | 0.1573 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 7514 (7466 with decision logging, v16+)
- Markets with a signal: 2158
- Alerts attempted: 995 · delivered: 976 · delivery failed: 19
- Simulated fills (quote available, size not verified): 254
- Expired alerts: 722 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 876 markets, would have won 604, +831.22 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 385 markets, would have won 310, +1055.98 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 6 markets, would have won 2, -11.45 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 4 markets, would have won 3, -1.64 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 46 markets, would have won 36, +68.23 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 924/976 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 7856 · valid comparisons: 7130
- Missing/untrusted: 163 sampling gaps (>6s hole or <20 samples), 525 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-0.78, typical gap $16.00, worst $559.71
- Coinbase would have named the wrong winner: 149/7130 (2.1%)
- Rounds settling within $10 of the target: 850, wrong winner 138 (16%)
- Rounds settling within $25 of the target: 2090, wrong winner 145 (7%)
- Rounds settling within $50 of the target: 3653, wrong winner 145 (4%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 975 (goal: 300)
- Simulated paper trades: 254 · no-trade (expired/unconfirmed): 721
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 105/254 = 41% vs break-even 45.1% (price paid + fee)
- Paper P&L after fees: -300.44 at $10 a trade · max drawdown: -374.55

## Ticket speed (measured, not assumed)

- Tickets: 995
- Coinbase trade -> we received it: median 1000 ms (worst 68257)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 24 ms (worst 184)
- Price read -> decision made: median 69 ms (worst 614)
- Decision -> Discord accepted: median 1625 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 487/975 | 488 | 0 | +489.74 |
| 10s | 424/975 | 551 | 0 | +343.23 |
| 20s | 351/975 | 624 | 0 | +29.42 |
| 30s | 254/975 | 721 | 0 | -300.44 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 715 · loops: 1179559 · loops over 5s: 68 (0.01%)
- Worst single loop: 11.0s · longest gap between BTC prices: 1162.7s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
