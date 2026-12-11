---
polybot_auto: true
updated: 2026-12-11 16:19 UTC
tags: [brain, status]
---
# System Status

> [!important] PAPER_ONLY · LIVE EXECUTION DISABLED · budget $0
> Source of truth: `data/system/status.json` (generated 2026-12-11T16:19:26Z, SHA `ec2fe1a`). This note is a mirror; the numbers come from deterministic code, never from an AI summary.

## Experiments
- 5m (frozen v18+): 162/100 screening · 162/300 research · -164.66 after fees · win 43% vs break-even 45% · max drawdown -244.04
- Maker15 (frozen): 149 fills · first-100 verdict **FAILED** (74.0% vs 75.3%, needed +3) · all fills -99.61
- Strategy #1 (12-minute method): PAUSED_BY_OWNER · trend definition PENDING_OWNER_APPROVAL · collecting: False

## Health
- Agents 13/13 green · tests PASS (89 passed, 0 failed) · Gemini NO_KEY
- Fees: judged 5m 0.095 · observed 5m ['0.11'] · 15m ['0.11'] (see [[Fee Audit]])

| Data | State | Age |
|---|---|---|
| 5m tickets | OK | 1.66h (limit 8h) |
| SAFE signals | OK | 0.36h (limit 8h) |

## Owner decisions open
- **L2-book-logging**: Approve logging the top-3 order book at alert time and each delay in the 5m bot (no scoring change)?

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
