---
polybot_auto: true
updated: 2026-12-10 15:18 UTC
tags: [results, experiment/5m]
---
# 📈 5-Minute Research Report (all detail)

# polybot report

Updated 2026-12-10 14:23 UTC | 20064 checkpoints logged | 19324 graded | 4088 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4040 settled rounds observed · 613 alerts (605 delivered) · **155 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 96/3859 valid rounds (2.5%) where Coinbase points at the wrong winner · missing 348
2. **Model vs market accuracy (Brier, lower is better):** model 0.1542 vs market 0.1580 on 4040 rounds -> model sharper
3. **Simulated profit after fees:** -179.11 on 155 trades of $10 · win rate 42% vs break-even 45%, 95% range per trade -3.00 to +0.69
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 155 trades at the live 0.11 coefficient -192.44 · zero fee -94.83. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 271/605 · 10s 251/605 · 20s 214/605 · 30s 155/605
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 383 runs, stalls over 5s 33/631857 loops, longest BTC price gap 21.8s · checks with no market quote 629/19792 (book fallback used 7570) · bad close samples 80 · undelivered alerts 8 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 155/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 155/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 370/604 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 155 tickets at every delay (right 65/155): 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 116, of which right 81/116. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3690 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3653 | 66.2% | 65.4% | +0.007 | -0.007 to +0.022 | $+273.51 | NO EDGE |
| Lean (bet the side BTC is on now) | 3656 | 68.0% | 67.6% | +0.004 | -0.011 to +0.018 | $+128.67 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1859 | 44.9% | 38.2% | +0.067 | +0.047 to +0.087 | $+1243.37 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 739 | 63.2% | 50.6% | +0.126 | +0.092 to +0.160 | $+932.31 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2041 vs market 0.2108 -> **model is sharper**

## 3:30 left (3904 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3856 | 66.5% | 64.4% | +0.021 | +0.008 to +0.035 | $+824.20 | PASSES |
| Lean (bet the side BTC is on now) | 3862 | 72.9% | 71.7% | +0.011 | -0.002 to +0.025 | $+434.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2245 | 37.9% | 32.9% | +0.050 | +0.032 to +0.067 | $+1119.15 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 434 | 63.4% | 51.4% | +0.119 | +0.075 to +0.163 | $+517.41 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1828 vs market 0.1870 -> **model is sharper**

## 3:00 left (3929 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3862 | 66.9% | 63.6% | +0.033 | +0.020 to +0.046 | $+1274.17 | PASSES |
| Lean (bet the side BTC is on now) | 3866 | 76.1% | 75.4% | +0.007 | -0.006 to +0.020 | $+276.47 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2499 | 31.7% | 28.1% | +0.037 | +0.021 to +0.052 | $+914.02 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 153 | 87.6% | 72.4% | +0.152 | +0.099 to +0.205 | $+232.15 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1643 vs market 0.1667 -> **model is sharper**

## 2:00 left (3929 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3630 | 61.4% | 59.3% | +0.022 | +0.010 to +0.033 | $+783.82 | PASSES |
| Lean (bet the side BTC is on now) | 3562 | 82.3% | 80.2% | +0.020 | +0.009 to +0.032 | $+727.22 | PASSES |
| Edge (model beats the ask by 3c+) | 2958 | 20.4% | 19.1% | +0.013 | +0.001 to +0.024 | $+377.29 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 97 | 90.7% | 73.0% | +0.177 | +0.119 to +0.236 | $+172.02 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1271 vs market 0.1259 -> **market is sharper**

## 1:00 left (3872 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 2850 | 49.3% | 45.9% | +0.034 | +0.023 to +0.045 | $+960.46 | PASSES |
| Lean (bet the side BTC is on now) | 2332 | 86.5% | 81.2% | +0.053 | +0.040 to +0.067 | $+1243.71 | PASSES |
| Edge (model beats the ask by 3c+) | 3419 | 14.7% | 11.7% | +0.029 | +0.021 to +0.038 | $+1006.01 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0811 vs market 0.0886 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4057, bias $-0.01, sd $0.26 (set BASIS_SD near 0)
- spot at open: n=4056, bias $-4.03, sd $36.11 (set BASIS_SD near 36)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 4771 | 2414 | 55% | 57% |
| 60%-70% | 4283 | 2588 | 65% | 71% |
| 70%-80% | 3463 | 2319 | 75% | 83% |
| 80%-90% | 6796 | 3038 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4040 | 19144 | 0.1542 | 0.158 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4088 (4040 with decision logging, v16+)
- Markets with a signal: 1294
- Alerts attempted: 613 · delivered: 605 · delivery failed: 8
- Simulated fills (quote available, size not verified): 155
- Expired alerts: 450 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 512 markets, would have won 352, +489.51 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 236 markets, would have won 187, +633.90 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 23 markets, would have won 16, +16.83 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 559/605 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4207 · valid comparisons: 3859
- Missing/untrusted: 80 sampling gaps (>6s hole or <20 samples), 236 not settled yet, 32 without a published settlement price
- Coinbase minus settlement: bias $-3.14, typical gap $8.08, worst $359.05
- Coinbase would have named the wrong winner: 96/3859 (2.5%)
- Rounds settling within $10 of the target: 401, wrong winner 90 (22%)
- Rounds settling within $25 of the target: 988, wrong winner 96 (10%)
- Rounds settling within $50 of the target: 1758, wrong winner 96 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 604 (goal: 300)
- Simulated paper trades: 155 · no-trade (expired/unconfirmed): 449
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 65/155 = 42% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -179.11 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 613
- Coinbase trade -> we received it: median 975 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1608 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 271/604 | 333 | 0 | +264.93 |
| 10s | 251/604 | 353 | 0 | +203.38 |
| 20s | 214/604 | 390 | 0 | +19.16 |
| 30s | 155/604 | 449 | 0 | -179.11 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 383 · loops: 631857 · loops over 5s: 33 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
