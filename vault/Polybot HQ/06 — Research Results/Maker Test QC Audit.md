---
polybot_auto: true
updated: 2026-11-30 01:59 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-11-29 23:44 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

## Integrity audit

- Orders re-checked: 148 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 148/148 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **22** · recorded ask more than 5c from the last print: 54
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 54/148 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (53/53 recomputed), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: +12.23 (88 orders) · on flagged-quote orders: -30.52 (60)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 3.60 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -44.29 on 148 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (needs Jacob's approval, would start a separately labelled cohort): read the ask from the order book at post time. Not applied: the running cohort stays frozen.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **148** · filled **96** · unfilled 52 · span 2026-11-26 14:27 to 2026-11-29 21:57 UTC (4 calendar days, 21 four-hour blocks)
- **P&L per posted order: -0.12** (total -18.29 over 148 posted). 95% range by day blocks: not shown (needs 5+ blocks) · by 4-hour blocks: -0.90 to +0.67
- P&L per fill: -0.19 · if a 0.0175 maker fee applied: total -22.91
- Equal-weight: win 72.9% vs break-even 75.0% (-2.1 pts)
- **Contract-weighted: win 68.3% vs break-even 69.7% (-1.4 pts)** over 1326 contracts
- Worst single loss -9.96 · max drawdown -100.89

## Adverse selection (fill rate depends on the outcome)

- Signal right on 122/148 posted orders (82%).
- **Fill rate when our side WON: 70/122 (57%) · when it LOST: 26/26 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 148 posted signals: **+38.13** (+0.26 per order) vs maker -18.29
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 20 | 16 | 38% | -14.90 | -0.74 |
| ask 60-85c | 46 | 38 | 66% | -13.59 | -0.30 |
| ask 85c+ | 82 | 42 | 93% | +10.20 | +0.12 |
| 00-08 ET | 46 | 27 | 78% | +0.15 | +0.00 |
| 08-16 ET | 52 | 34 | 79% | +19.34 | +0.37 |
| 16-24 ET | 50 | 35 | 63% | -37.78 | -0.76 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 40 | 25 | 72% | -16.69 | -0.42 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
