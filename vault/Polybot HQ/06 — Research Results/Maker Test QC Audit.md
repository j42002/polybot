---
polybot_auto: true
updated: 2026-12-02 11:11 UTC
tags: [results, experiment/maker15, audit]
---
# 🔍 Maker Test QC Audit

# maker15 QC audit (read-only)

Generated 2026-12-02 04:32 UTC from data/maker15/orders.csv. Does not change maker15.py, its rules or its data. Requested in ChatGPT's QC review (PR #9).

## Integrity audit

- Orders re-checked: 205 · fetch errors: 0 · incomplete pagination: 0
- Duplicate trade IDs: 0 · wrong-ticker prints: 0 · block trades seen (excluded by the rule): 0 · unordered pages: 0
- **Fill status recomputed on deduplicated, complete trade lists: 205/205 match the recorded status**
- Marketable at post (a print below our limit in the 2 min before posting, so we might have been a taker): **38** · recorded ask more than 5c from the last print: 85
- Age of the last print before posting (s): median 0, max 0
- Series fee fields now: `{'fee_multiplier': 1, 'fee_type': 'quadratic'}`

### Quote staleness (discovered issue: design faithfulness, not fill correctness)

- The ask maker15 records comes from the `/markets` list. On 85/205 orders it was more than 5c from trades printing in the same second, so the posted limit was often not really 'ask minus 2c'. Fill grading stays valid for the limit actually posted (53/53 recomputed), but the test is not cleanly testing its stated rule.
- Maker P&L on clean-quote orders: -18.66 (112 orders) · on flagged-quote orders: -17.57 (93)
- Marketable-at-post orders would really have executed at once as takers: a taker fee at the limit would cost 7.13 in total (and the price could only have been better). Not material to P&L.
- **Taker counterfactual at the last real print** (instead of the stale ask): -71.93 on 205 orders vs maker P&L in the headline below. The stale-ask taker line further down is kept for transparency but is not reliable.
- Proposed fix (needs Jacob's approval, would start a separately labelled cohort): read the ask from the order book at post time. Not applied: the running cohort stays frozen.

Per-order detail: data/maker15_audit/audit.csv.

## Headline numbers (unfilled orders count as $0, never as earned)

- Orders posted **205** · filled **135** · unfilled 70 · span 2026-11-26 14:27 to 2026-12-02 04:27 UTC (7 calendar days, 33 four-hour blocks)
- **P&L per posted order: -0.18** (total -36.23 over 205 posted). 95% range by day blocks: -0.63 to +0.41 · by 4-hour blocks: -0.82 to +0.49
- P&L per fill: -0.27 · if a 0.0175 maker fee applied: total -42.79
- Equal-weight: win 72.6% vs break-even 74.6% (-2.0 pts)
- **Contract-weighted: win 64.4% vs break-even 66.2% (-1.8 pts)** over 1965 contracts
- Worst single loss -10.00 · max drawdown -100.89

## Adverse selection (fill rate depends on the outcome)

- Signal right on 168/205 posted orders (82%).
- **Fill rate when our side WON: 98/168 (58%) · when it LOST: 37/37 (100%)**
- A resting buy fills when the price falls through it. Losers always fall, so they always fill; many winners never come back down.

## Same orders, as taker buys at the RECORDED ask (unreliable: that ask is often stale, see the audit above)

- Taker P&L on the same 205 posted signals: **+28.21** (+0.14 per order) vs maker -36.23
- Shows whether the cheaper price or the signal itself is doing the work. Exploratory, not part of the frozen rule.

## Splits (exploratory; small cells)

| Split | posted | filled | win of fills | P&L | P&L / posted |
|---|---|---|---|---|---|
| ask under 60c | 30 | 26 | 42% | -13.17 | -0.44 |
| ask 60-85c | 64 | 50 | 66% | -27.16 | -0.42 |
| ask 85c+ | 111 | 59 | 92% | +4.10 | +0.04 |
| 00-08 ET | 66 | 42 | 76% | -11.15 | -0.17 |
| 08-16 ET | 67 | 44 | 77% | +39.15 | +0.58 |
| 16-24 ET | 72 | 49 | 65% | -64.23 | -0.89 |
| day 2026-11-26 | 17 | 11 | 82% | +28.34 | +1.67 |
| day 2026-11-27 | 48 | 32 | 72% | +1.95 | +0.04 |
| day 2026-11-28 | 43 | 28 | 71% | -31.89 | -0.74 |
| day 2026-11-29 | 40 | 25 | 72% | -16.69 | -0.42 |
| day 2026-11-30 | 24 | 16 | 81% | +15.37 | +0.64 |
| day 2026-12-01 | 28 | 19 | 63% | -26.22 | -0.94 |
| day 2026-12-02 | 5 | 4 | 75% | -7.09 | -1.42 |

Small cells: these splits describe the sample, they are not findings. Nothing here changes the frozen rule.

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
