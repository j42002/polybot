# Claude context packet (generated 2026-12-22T07:29:37Z, SHA 3fc4981)

Read this, `PROJECT_INSTRUCTIONS.md` and `lab/claude/BACKLOG.json`. Do not re-read the repo to learn state.

- Mode: PAPER_ONLY · live execution DISABLED · budget $0
- 5m (frozen v18+): 246/100 screening, 246/300 research · -294.81 after fees · win 41% vs break-even 45%
- Maker15 (STOPPED 2026-12-02, archived): 149 fills · first-100 verdict FAILED · all fills -99.61
- SAFE forward test (safe5-v1): COLLECTING · 107/300 trades
- Strategy #1: PAUSED_BY_OWNER (trend definition PENDING_OWNER_APPROVAL)
- Agents: 13/13 green · tests: {'state': 'PASS', 'passed': 89, 'failed': 0}
- Gemini: NO_KEY (GEMINI_API_KEY secret is empty in the 5m run (run 46506067106); no requests made)
- Fees: judged 5m 0.095 · observed 5m ['0.11'] · 15m ['0.11']
- Freshness: 5m tickets OK, SAFE signals OK

## Owner decisions open
- L2-book-logging: Approve logging the top-3 order book at alert time and each delay in the 5m bot (no scoring change)?

## Blockers
- D2-s1-trend-definition: PAUSED by owner 2026-12-02 (T4 launch superseded) while SAFE and v18+ run
- D3-s1-recorder: paused with Strategy #1 (owner 2026-12-02)
- E2-gemini-key: DEFERRED by owner 2026-12-02
- F2-category-live-scan: Maintenance mode from 2026-12-03 (ChatGPT post-integration QC; Jacob approved PR #17 and QL-0002). Resume only with Jacob's approval.
- G2-mirror-depth: Maintenance mode from 2026-12-03 (ChatGPT post-integration QC; Jacob approved PR #17 and QL-0002). Resume only with Jacob's approval.
- H1-debate-room: Maintenance mode from 2026-12-03 (ChatGPT post-integration QC; Jacob approved PR #17 and QL-0002). Resume only with Jacob's approval.
- L2-book-logging: logging change to the frozen 5m bot; needs owner approval
- L3-settle-ids: Maintenance mode from 2026-12-03 (ChatGPT post-integration QC; Jacob approved PR #17 and QL-0002). Resume only with Jacob's approval.
- L4-right-among-available: Maintenance mode from 2026-12-03 (ChatGPT post-integration QC; Jacob approved PR #17 and QL-0002). Resume only with Jacob's approval.

## Next task: None

## Hard rules
- Paper only, $0, no credentials, no order code, no new schedule or data collection without Jacob.
- Frozen: agent.py scoring, grade.py scoring, maker15.py, backtest15.py, PREREG files, fee fingerprints (tests/test_fees.py).
- Run `python -m pytest -q tests` before and after any change.
