---
polybot_auto: true
updated: 2026-11-30 22:15 UTC
tags: [experiment, prereg, draft]
---
# Strategy 1 — 12-Minute Method (prereg draft)


**Status: DRAFT. NOT FROZEN. NO JUDGED COLLECTION.** Experiment id `S1-BTC15M-12MIN`, harness `s1-draft-0`.
Freezing requires Jacob's explicit written approval of the trend definition and of starting collection.

## 1. The rule, exactly as given

At 12:00 elapsed (3:00 left) in each Polymarket US BTC 15-minute Up/Down round:
- predict **UP** if BTC is trending up;
- predict **DOWN** if BTC is trending down.

Nothing is added: no RSI, MACD, volume, order-book, odds cap, confidence gate, volatility filter, stops, sizing, entry-price filter or extra skip rule. Data-health skips (no quote, stale quote, missing input, outside the timing tolerance) are recorded, never hidden.

## 2. TREND DEFINITION: **PENDING OWNER APPROVAL**

The source (a TikTok creator, issue #1) never defines "trending". ChatGPT noted the transcript carried a referral code and deposit bonus, which is a promotional conflict and not evidence (evidence label **D**). Candidate readings:

| ID | Plain English | Deterministic rule | Already seen on history? |
|---|---|---|---|
| T1_LEAN | BTC is above or below where the round started | BTC at T ≥ official price-to-beat → Up, else Down | **Yes.** Kalshi Phase 1: 3,854 trades, 77.5% won vs 80.1% break-even, −$1,864.83 |
| T2_MOMENTUM60 | BTC rose or fell over the last minute | BTC(T) vs BTC(T−60s); equal = no trend | **Yes.** 3,809 trades, 52.1% vs 53.4%, −$1,684.34 |
| T3_AGREE | Both of the above point the same way | T1 = T2 → that side; otherwise no trend | **Yes.** Phase 1 primary: 2,022 trades, 78.1% vs 80.9%, −$632.13. Refuted; Jacob confirmed 2026-11-26 |
| T4_SLOPE12 | Over all 12 minutes, the line through BTC slopes up or down | sign of the least-squares slope of 12 one-minute BTC values | No |
| T5_MARKET_FAVOURITE | The side the market itself prices above 50c | Up mid > 0.5 → Up; < 0.5 → Down | No (close to T1 in practice) |

**Disclosure:**
- T1–T3 results on Kalshi history are already known to the team. Choosing among them **now** is choosing after seeing outcomes.
- Those results came from another venue (Kalshi), but it is the same underlying event: Phase 1 found the same winner in 696/696 matched windows.
- A fair forward test of any candidate is still a new test on Polymarket US prices. The reason for picking it must be recorded **before** collection, and it must not be "it looked best."

Draft recommendation, for discussion only: pick by what the creator most plausibly meant, not by past performance. The owner decides.

## 3. Timing and data

- Decision time T = round start + 720s. Fire only if the decision snapshot is inside **±10s** (draft value).
- Visible data = observations **received** at or before T. Anything later never enters (tested).
- Official reference: the Polymarket US event `priceToBeat` and `settlementPx` (BRTI 60s average). Coinbase BTC may be a trend **input** if the approved rule needs a live BTC value. It never decides the winner.
- Quote: best bid/ask for both sides from the gateway (`bbo`, falling back to `book`; the source is recorded). Quotes older than **5s** at T are STALE and skipped (draft value). Depth is recorded when available, otherwise `DEPTH_UNKNOWN`. It is never synthesized.
- Fee: that market's live `feeCoefficient` and fee-enabled state, stored on every row (currently 0.11; see `lab/fees/FEE_AUDIT.md`).

## 4. Simulated fill model (paper only)

- Entry = the recorded ask of the chosen side at T. $10 per round. Held to settlement.
- P&L = shares × (1 − ask) − fee if right; −($10 + fee) if wrong.
- This is the quoted price, not a proven fill. Execution delay sensitivity is reported separately: the ask at T+30s and T+60s, if recorded.

## 5. Sample, outcome and gates (draft)

- Primary outcome: after-fee P&L per round with a 95% interval, against the price actually paid. Win rate is never the verdict.
- Sample: 300 eligible rounds with a settled outcome. Screening look at 100, reported as "not proof".
- Missingness ceiling: if more than 20% of rounds are skipped for data reasons, the run is flagged INCOMPLETE and not judged.
- PASS needs all of:
  - the lower 95% bound of P&L per round > 0 after the recorded fee;
  - still > 0 under the +1c stress line;
  - no single calendar week supplies more than half the profit;
  - both chronological halves positive.
- Otherwise FAIL or INCONCLUSIVE, stated plainly.
- Reported every time (`lab/strategy12/report.py`):
  - rounds seen, eligible, signal / no signal, missing or stale quote, unresolved;
  - wins and losses, raw win rate, average entry and break-even;
  - P&L total and per round, 95% interval, max drawdown;
  - spread, depth known, missingness;
  - time blocks, price buckets;
  - fee sensitivity: recorded fee, zero, +1c, 0.095 historical.
- A result that arrives before its prediction is counted INVALID and excluded (tested).

## 6. What freezing will mean

- Jacob approves one trend ID in writing.
- A commit sets `TREND_DEFINITION`, bumps `STRATEGY_VERSION`, renames this file `PREREG.md`, and records its SHA.
- From then on the rule, thresholds and gates cannot change during the judged sample. Any change = a new experiment id.
- Collection itself needs a second, separate approval: it adds a data-collection job.

## 7. Evidence labels

- **A**: official / reproducible raw data (gateway quotes, settlementPx, our raw logs).
- **B**: scholarly research.
- **C**: public code or creator claims not independently verified.
- **D**: social-media claims (the TikTok source).

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
