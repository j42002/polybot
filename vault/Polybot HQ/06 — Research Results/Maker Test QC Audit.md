---
polybot_auto: true
updated: 2026-11-29 19:31 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-11-29 17:15 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

## Integrity audit

- Orders re-checked: 143 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 143/143 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **21** · recorded ask more than 5c from the last print: 54
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 54/143 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (53/53 recomputed), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: +21.57 (84 orders) · on flagged-quote orders: -32.17 (59)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 3.50 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -37.41 on 143 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (needs Jacob's approval, would start a separately labelled cohort): read the ask from the order book at post time. Not applied: the running cohort stays frozen.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **143** · filled **93** · unfilled 50 · span 2026-11-26 14:27 to 2026-11-29 16:42 UTC (4 calendar days, 20 four-hour blocks)
- **P&L per posted order: -0.07** (total -10.60 over 143 posted). 95% range by day blocks: not shown (needs 5+ blocks) · by 4-hour blocks: -0.84 to +0.73
- P&L per fill: -0.11 · if a 0.0175 maker fee applied: total -15.14
- Equal-weight: win 73.1% vs break-even 74.6% (-1.5 pts)
- **Contract-weighted: win 68.4% vs break-even 69.3% (-0.8 pts)** over 1293 contracts
- Worst single loss -9.96 · max drawdown -100.89

## Adverse selection (fill rate depends on the outcome)

- Signal right on 118/143 posted orders (83%).
- **Fill rate when our side WON: 68/118 (58%) · when it LOST: 25/25 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 143 posted signals: **+45.05** (+0.32 per order) vs maker -10.60
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 20 | 16 | 38% | -14.90 | -0.74 |
| ask 60-85c | 45 | 37 | 68% | -3.75 | -0.08 |
| ask 85c+ | 78 | 40 | 92% | +8.05 | +0.10 |
| 00-08 ET | 46 | 27 | 78% | +0.15 | +0.00 |
| 08-16 ET | 48 | 32 | 81% | +27.53 | +0.57 |
| 16-24 ET | 49 | 34 | 62% | -38.28 | -0.78 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 35 | 22 | 73% | -9.00 | -0.26 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
