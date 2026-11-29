---
polybot_auto: true
updated: 2026-11-29 02:37 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-11-29 00:35 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

## Integrity audit

- Orders re-checked: 109 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 109/109 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **16** · recorded ask more than 5c from the last print: 40
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 40/109 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (53/53 recomputed), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: +27.90 (65 orders) · on flagged-quote orders: -29.50 (44)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 2.68 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -19.12 on 109 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (needs Jacob's approval, would start a separately labelled cohort): read the ask from the order book at post time. Not applied: the running cohort stays frozen.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **109** · filled **71** · unfilled 38 · span 2026-11-26 14:27 to 2026-11-29 00:12 UTC (4 calendar days, 16 four-hour blocks)
- **P&L per posted order: -0.01** (total -1.60 over 109 posted). 95% range by day blocks: not shown (needs 5+ blocks) · by 4-hour blocks: -0.87 to +0.88
- P&L per fill: -0.02 · if a 0.0175 maker fee applied: total -5.10
- Equal-weight: win 73.2% vs break-even 73.9% (-0.7 pts)
- **Contract-weighted: win 67.8% vs break-even 67.9% (-0.2 pts)** over 1005 contracts
- Worst single loss -9.96 · max drawdown -67.86

## Adverse selection (fill rate depends on the outcome)

- Signal right on 90/109 posted orders (83%).
- **Fill rate when our side WON: 52/90 (58%) · when it LOST: 19/19 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 109 posted signals: **+29.17** (+0.27 per order) vs maker -1.60
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 18 | 15 | 40% | -5.24 | -0.29 |
| ask 60-85c | 30 | 24 | 67% | -5.79 | -0.19 |
| ask 85c+ | 61 | 32 | 94% | +9.43 | +0.15 |
| 00-08 ET | 30 | 17 | 76% | -12.24 | -0.41 |
| 08-16 ET | 40 | 27 | 78% | +20.09 | +0.50 |
| 16-24 ET | 39 | 27 | 67% | -9.45 | -0.24 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 1 | 0 | - | +0.00 | +0.00 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
