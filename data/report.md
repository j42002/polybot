# polybot report

Updated 2026-12-11 18:50 UTC | 21632 checkpoints logged | 20542 graded | 4396 windows settled

PAPER ONLY. Two sizes, never mixed: the research report and tickets risk **$10 per trade** (shares = $10 / price); the detail tables below show P&L per $1 share and a Total at **10 shares per bet**. Breakeven = win rate needed after the fee (price + fee).

## Research report: experiment v18+ only

Strategy and model are frozen during this experiment. Older versions had known measurement bugs and are excluded.

**Data:** 4348 settled rounds observed · 654 alerts (644 delivered) · **163 simulated trades**. Rounds observed are not trades.

1. **Settlement disagreement:** 97/4157 valid rounds (2.3%) where Coinbase points at the wrong winner · missing 380
2. **Model vs market accuracy (Brier, lower is better):** model 0.1537 vs market 0.1578 on 4348 rounds -> model sharper
3. **Simulated profit after fees:** -145.88 on 163 trades of $10 · win rate 43% vs break-even 45%, 95% range per trade -2.70 to +0.91
   - *Fee sensitivity (reporting only; the score above uses the frozen 0.095):* same 163 trades at the live 0.11 coefficient -159.90 · zero fee -57.21. 0.11 was first read live on 2026-11-28; the coefficient in force on earlier trade dates is unknown.
4. **Quote available at simulated tap (size not verified):** 5s 286/644 · 10s 265/644 · 20s 226/644 · 30s 163/644
5. **Max drawdown:** -244.04
6. **Loop health and missing data:** 413 runs, stalls over 5s 39/681342 loops, longest BTC price gap 21.8s · checks with no market quote 979/21360 (book fallback used 7973) · bad close samples 88 · undelivered alerts 10 · unconfirmed price checks 0
7. **Gemini:** not enabled or no opinions yet

**Thresholds (reported separately, never merged):** screening milestone 163/100 (set by Jacob 2026-11-26: a first look, not proof) · research target 163/300 (pre-registered: nothing is judged before 300 separate settled rounds with simulated trades).

**Speed vs picks (reporting only, quote availability not verified fills):**

- Picks: the side was right on 394/643 delivered alerts (61%) vs average break-even 51% at the alert price.
- Same 163 tickets at every delay (right 70/163): 5s -181.49 · 10s -189.28 · 20s -179.95 · 30s -145.88. Within the same tickets, waiting barely changes the result.
- Buyable at 5s but gone by 30s: 123, of which right 86/123. Correct calls get priced in fastest, so slower taps keep a larger share of wrong calls.

---

# Detail and history (ALL versions, mixed models; for context, not evidence)

## 4:00 left (3882 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3842 | 65.9% | 65.4% | +0.004 | -0.010 to +0.019 | $+171.49 | NO EDGE |
| Lean (bet the side BTC is on now) | 3845 | 67.9% | 67.7% | +0.003 | -0.012 to +0.017 | $+100.12 | NO EDGE |
| Edge (model beats the ask by 3c+) | 1954 | 45.1% | 38.2% | +0.069 | +0.050 to +0.089 | $+1354.94 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 771 | 63.3% | 50.6% | +0.127 | +0.093 to +0.160 | $+978.32 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.2044 vs market 0.2111 -> **model is sharper**

## 3:30 left (4121 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4069 | 66.4% | 64.3% | +0.021 | +0.008 to +0.034 | $+855.22 | PASSES |
| Lean (bet the side BTC is on now) | 4075 | 72.8% | 71.7% | +0.011 | -0.003 to +0.024 | $+434.58 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2367 | 38.2% | 32.9% | +0.053 | +0.036 to +0.070 | $+1249.11 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 466 | 63.3% | 51.5% | +0.118 | +0.076 to +0.161 | $+551.30 | PASSES |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.1829 vs market 0.1877 -> **model is sharper**

## 3:00 left (4168 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 4095 | 67.0% | 63.6% | +0.034 | +0.021 to +0.046 | $+1380.03 | PASSES |
| Lean (bet the side BTC is on now) | 4099 | 76.1% | 75.3% | +0.008 | -0.005 to +0.020 | $+311.33 | NO EDGE |
| Edge (model beats the ask by 3c+) | 2634 | 32.1% | 28.1% | +0.039 | +0.024 to +0.054 | $+1037.58 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 158 | 86.7% | 72.4% | +0.143 | +0.089 to +0.197 | $+226.49 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1645 vs market 0.1673 -> **model is sharper**

## 2:00 left (4206 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3888 | 61.8% | 59.4% | +0.024 | +0.012 to +0.035 | $+920.94 | PASSES |
| Lean (bet the side BTC is on now) | 3817 | 82.6% | 80.3% | +0.023 | +0.012 to +0.035 | $+893.34 | PASSES |
| Edge (model beats the ask by 3c+) | 3151 | 20.7% | 19.1% | +0.016 | +0.004 to +0.027 | $+491.47 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 103 | 90.3% | 72.9% | +0.174 | +0.116 to +0.232 | $+179.31 | INCONCLUSIVE (need 300+) |

Brier (lower is better): model 0.1264 vs market 0.1261 -> **market is sharper**

## 1:00 left (4165 windows)

| Strategy | Bets | Hit | Breakeven | Per bet | 95% CI | Total | Verdict |
|---|---|---|---|---|---|---|---|
| Momentum (bet the last-60s direction) | 3065 | 49.2% | 45.8% | +0.034 | +0.023 to +0.044 | $+1029.83 | PASSES |
| Lean (bet the side BTC is on now) | 2507 | 86.9% | 81.4% | +0.055 | +0.042 to +0.068 | $+1386.31 | PASSES |
| Edge (model beats the ask by 3c+) | 3676 | 14.5% | 11.7% | +0.028 | +0.020 to +0.036 | $+1038.93 | PASSES |
| JJ (60-90s in, 35-70c ask, model +4c) | 0 | - | - | - | - | - | no bets |
| SAFE (model 75%+, 55-85c ask, +4c, 3:00/2:00 left) | 0 | - | - | - | - | - | no bets |

Brier (lower is better): model 0.0799 vs market 0.0872 -> **model is sharper**

## Price-to-beat proxy (Coinbase vs real Chainlink)

- 60s average: n=4362, bias $-0.01, sd $0.25 (set BASIS_SD near 0)
- spot at open: n=4361, bias $-3.79, sd $35.37 (set BASIS_SD near 35)

## Is the model estimate honest? (calibration)

| Bot said | Checks | Separate markets | Said (avg) | Actually won |
|---|---|---|---|---|
| 50%-60% | 5031 | 2558 | 55% | 57% |
| 60%-70% | 4536 | 2750 | 65% | 71% |
| 70%-80% | 3678 | 2471 | 75% | 83% |
| 80%-90% | 7286 | 3287 | 87% | 97% |
| 90%-100% | 11 | 9 | 96% | 91% |

These are the live predictions as logged before each round settled, so they are out of sample.
Checks in one market move together: trust 'Separate markets', not 'Checks'.
If 'Actually won' sits well below 'Said', the model is overconfident.

## Model tuning

- **Model frozen for the experiment:** rw-m1.4-c0.88-b15. Automatic tuning is off; data/model_tune.json is neither written nor read.

## Forward test (untouched data)

| Model | Separate markets | Checks | Model Brier | Market Brier | Sharper |
|---|---|---|---|---|---|
| rw-m1.4-c0.88-b15 | 4348 | 20362 | 0.1537 | 0.1578 | model |
- Read only after 100+ separate markets per model. Brier: lower is better.

## Research dashboard (funnel)

- Markets observed and settled: 4396 (4348 with decision logging, v16+)
- Markets with a signal: 1364
- Alerts attempted: 654 · delivered: 644 · delivery failed: 10
- Simulated fills (quote available, size not verified): 163
- Expired alerts: 481 · unconfirmed price checks: 0
- Missed opportunities (blocked by a filter; P&L at the signal price is hypothetical):
  - BELOW_BAR: 534 markets, would have won 365, +489.62 at 10 shares. Negative = the filter saved money.
  - EDGE_CAP: 246 markets, would have won 197, +680.12 at 10 shares. Negative = the filter saved money.
  - SKIP_CHOP: 1 markets, would have won 1, +3.28 at 10 shares. Negative = the filter saved money.
  - SKIP_PRICE_MOVED: 3 markets, would have won 2, -4.54 at 10 shares. Negative = the filter saved money.
  - SKIP_SPIKE: 24 markets, would have won 17, +21.89 at 10 shares. Negative = the filter saved money.
- Liquidity (units UNVERIFIED, not used): 597/644 simulated taps showed ask size >= $10 worth

## Settlement check (Coinbase vs the real settlement price, v18+)

- Rounds with a logged close: 4537 · valid comparisons: 4157
- Missing/untrusted: 88 sampling gaps (>6s hole or <20 samples), 254 not settled yet, 38 without a published settlement price
- Coinbase minus settlement: bias $-2.77, typical gap $7.93, worst $359.05
- Coinbase would have named the wrong winner: 97/4157 (2.3%)
- Rounds settling within $10 of the target: 425, wrong winner 91 (21%)
- Rounds settling within $25 of the target: 1058, wrong winner 97 (9%)
- Rounds settling within $50 of the target: 1895, wrong winner 97 (5%)

## Honest scoreboard (tickets)

- Independent settled markets with a ticket: 643 (goal: 300)
- Simulated paper trades: 163 · no-trade (expired/unconfirmed): 480
- 'Trade' = the best ask was within the limit at the simulated tap. Liquidity (size) is not verified,
  so this is simulated quote availability, not a proven fill.
- Win rate 70/163 = 43% vs break-even 44.9% (price paid + fee)
- Paper P&L after fees: -145.88 at $10 a trade · max drawdown: -244.04

## Ticket speed (measured, not assumed)

- Tickets: 654
- Coinbase trade -> we received it: median 987 ms (worst 11434)
- Coinbase request round trip: median 16 ms (worst 447)
- Polymarket quote round trip: median 25 ms (worst 184)
- Price read -> decision made: median 73 ms (worst 385)
- Decision -> Discord accepted: median 1611 ms (worst 10698)
- Time left on the timer when sent: median 237s
- Price checks ran late by: median 0.4s (over 3s = not trusted for a fill)

| Simulated tap after | Quote available | Expired | Unconfirmed | Paper P&L ($10 each) |
|---|---|---|---|---|
| 5s | 286/643 | 357 | 0 | +321.22 |
| 10s | 265/643 | 378 | 0 | +270.00 |
| 20s | 226/643 | 417 | 0 | +86.89 |
| 30s | 163/643 | 480 | 0 | -145.88 |
- Simulated quote availability, not verified fills: size at the ask is not known yet.
- Expired or unconfirmed = no trade.

## Loop health (are our timings trustworthy?)

- Runs: 413 · loops: 681342 · loops over 5s: 39 (0.01%)
- Worst single loop: 10.8s · longest gap between BTC prices: 21.8s
- Most common stall cause: spot
- A tick or price check during a stall is late; price checks over 3s late never count as a fill.

## Gemini second opinion

No graded tickets with a Gemini opinion yet.

## Legacy tickets (before v18: known measurement bugs, not evidence)

- 2 alerts, 1 counted as trades at the time, -10.54. Excluded from every number above.

_polybot grader v7_
