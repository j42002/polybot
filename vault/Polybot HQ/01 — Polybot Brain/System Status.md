---
polybot_auto: true
updated: 2026-12-01 12:06 UTC
tags: [brain, status]
---
# System Status

> [!important] PAPER_ONLY · LIVE EXECUTION DISABLED · budget $0
> Source of truth: `data/system/status.json` (generated 2026-12-01T12:06:51Z, SHA `6df2b6c`). This note is a mirror; the numbers come from deterministic code, never from an AI summary.

## Experiments
- 5m (frozen v18+): 94/100 screening · 94/300 research · -109.39 after fees · win 43% vs break-even 45% · max drawdown -157.53
- Maker15 (frozen): 118 fills · first-100 verdict **FAILED** (74.0% vs 75.3%, needed +3) · all fills -27.26
- Strategy #1 (12-minute method): AWAITING_OWNER_TREND_DEFINITION · trend definition PENDING_OWNER_APPROVAL · collecting: False

## Health
- Agents 13/13 green · tests PASS (38 passed, 0 failed) · Gemini NO_KEY
- Fees: judged 5m 0.095 · observed 5m ['0.11'] · 15m ['0.11'] (see [[Fee Audit]])

| Data | State | Age |
|---|---|---|
| 5m tickets | OK | 0.86h (limit 8h) |
| maker15 orders | OK | 0.41h (limit 3h) |
| mirror quotes | OK | 0.41h (limit 3h) |

## Owner decisions open
- **C2-fee-report-line**: Add the observed-fee (0.11) line to data/report.md as a labelled sensitivity line, or keep it only in lab/fees/SENSITIVITY.md?
- **D2-s1-trend-definition**: Is Strategy #1 back on? If yes, which trend definition (T1-T5 in PREREG_DRAFT.md), chosen for a reason other than past results?
- **D3-s1-recorder**: Approve a new read-only data-collection job for Strategy #1 (runs inside an existing workflow, no new schedule)?
- **E2-gemini-key**: Create a free Google AI Studio key and paste it as the GEMINI_API_KEY secret?
- **M1-maker-after-100**: Maker test failed at 100 fills. Keep it running unchanged as observation, or stop it?

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
