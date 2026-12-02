# Claude context packet (generated 2026-12-02T16:51:56Z, SHA deec8a6)

Read this, `PROJECT_INSTRUCTIONS.md` and `lab/claude/BACKLOG.json`. Do not re-read the repo to learn state.

- Mode: PAPER_ONLY · live execution DISABLED · budget $0
- 5m (frozen v18+): 100/100 screening, 100/300 research · -127.91 after fees · win 42% vs break-even 45%
- Maker15 (STOPPED 2026-12-02, archived): 147 fills · first-100 verdict FAILED · all fills -115.55
- SAFE forward test (safe5-v1): NOT_STARTED · 0/300 trades
- Strategy #1: AWAITING_OWNER_TREND_DEFINITION (trend definition PENDING_OWNER_APPROVAL)
- Agents: 13/13 green · tests: {'state': 'PASS', 'passed': 45, 'failed': 0}
- Gemini: NO_KEY (GEMINI_API_KEY secret is empty in the 5m run (run 46506067106); no requests made)
- Fees: judged 5m 0.095 · observed 5m ['0.11'] · 15m ['0.11']
- Freshness: 5m tickets OK, SAFE signals NOT_STARTED

## Owner decisions open
- C2-fee-report-line: Add the observed-fee (0.11) line to data/report.md as a labelled sensitivity line, or keep it only in lab/fees/SENSITIVITY.md?
- D2-s1-trend-definition: Is Strategy #1 back on? If yes, which trend definition (T1-T5 in PREREG_DRAFT.md), chosen for a reason other than past results?
- D3-s1-recorder: Approve a new read-only data-collection job for Strategy #1 (runs inside an existing workflow, no new schedule)?
- E2-gemini-key: Create a free Google AI Studio key and paste it as the GEMINI_API_KEY secret?
- S2-safe-forward-test: Merge the safe5 PR to start the SAFE forward test (lab/safe/PREREG_DRAFT.md)?

## Blockers
- C2-fee-report-line: needs owner + research director approval (reporting change on a frozen experiment's report)
- D2-s1-trend-definition: owner decision; 12-minute rule was refuted on history and new strategy work is paused (Jacob, 2026-11-26)
- D3-s1-recorder: new data collection requires explicit owner approval
- E2-gemini-key: only Jacob can create and paste the key (free tier, no billing)
- S2-safe-forward-test: needs Jacob's approval: merging the safe5 PR is the approval

## Next task: F2-category-live-scan

## Hard rules
- Paper only, $0, no credentials, no order code, no new schedule or data collection without Jacob.
- Frozen: agent.py scoring, grade.py scoring, maker15.py, backtest15.py, PREREG files, fee fingerprints (tests/test_fees.py).
- Run `python -m pytest -q tests` before and after any change.
