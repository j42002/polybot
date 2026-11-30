# Polybot repository audit

- Audited commit: `0acb68a911d52a451816a176d9015074adb689a6` (main, 567 commits), 2026-11-30.
- Method: read-only inventory. No experiment logic was changed while making this audit.
- Line numbers refer to the audited commit.

## 1. Architecture (what runs, in order)

| Layer | File | Role |
|---|---|---|
| Market data + paper signal (5m, frozen) | `agent.py` | Reads Polymarket US BTC 5m quotes and Coinbase BTC. Sends paper tickets to Discord and grades them at 30s. |
| Grader (5m) | `grade.py` | Official settlement (`settlementPx`, grade.py:101-108). Reports, Wilson/bootstrap intervals, milestone lines. |
| 15m Phase 1 backtest (frozen, finished) | `backtest15.py` | Kalshi KXBTC15M history. PREREG in `data/15m/PREREG.md` (frozen 2026-11-25, 389daf7). |
| Maker test (frozen) | `maker15.py` | Paper limit orders on the Kalshi 15m AGREE side at 12:00. PREREG in `data/maker15/PREREG.md` (9e350be). |
| Maker QC (read-only) | `audit_maker15.py` | Re-fetches trades, re-checks fills, stale quotes, splits. |
| Venue comparison (read-only) | `mirror15.py` | Same-moment Kalshi and Polymarket US quotes + live feeCoefficient. |
| QA agents | `hq_agents.py`, `blueprint.py` | 13 deterministic checks with planted-failure self-tests. |
| Team checks | `team_checks.py` | Secret scan, order-code scan, AI-cost scan, webhook routing. |
| Gemini (optional) | `team.py`, `lab_sync.py` | Free-tier second opinion and team board. Background only. |
| Relay | `relay.py` | GitHub ↔ Discord status cards. 12 comments/day cap. |
| Sharing | `share.py`, `ticket_card.py` | Discord report + PNG card. |
| Knowledge mirror | `vault_sync.py` | Obsidian vault, derived only. |
| Dormant | `account_watch.py` | Read-only signed GET of Jacob's account. **OFF** (agent.py:1072-1076, env `ACCOUNT_WATCH` set by no workflow). |
| Data merge | `sync_data.py` | Merges a run's data rows into latest main before commit (polybot.yml, share.yml). Data-safety, not scoring. |

## 2. Workflows and schedules (no new schedule added by this audit)

| Workflow | Triggers | Cron (UTC) | Secrets | Runs |
|---|---|---|---|---|
| polybot.yml | schedule, push, dispatch | `*/20 * * * *` | DISCORD_WEBHOOK, DISCORD_TEAM/RESEARCH_WEBHOOK, GEMINI_API_KEY | agent.py, grade.py, team.py board, share.py --daily |
| maker15.yml | schedule, push, dispatch | `5,25,45 * * * *` | none | maker15.py live/grade; separate `mirror` job: mirror15.py |
| audit-maker15.yml | push, workflow_run(maker15), dispatch | — | none | audit_maker15.py |
| backtest15.yml | push, dispatch | — | none | backtest15.py |
| team-checks.yml | schedule, push, dispatch | `11 1 * * *` | GITHUB_TOKEN, 3 webhooks | team_checks.py, hq_agents.py, blueprint.py |
| relay.yml | issue/comment, push, schedule, dispatch | `*/30 * * * *` | GITHUB_TOKEN, 2 webhooks | relay.py |
| claude-fast.yml | issue_comment, issues | — | CLAUDE_CODE_OAUTH_TOKEN (subscription, not API billing) | claude-code-action, outbox gate `relay.py validate` |
| lab.yml | issues, comment, push, schedule, dispatch | `17 13 * * *` | GEMINI_API_KEY | lab_sync.py |
| vault.yml | workflow_run, schedule, push, dispatch | `41 */3 * * *` | GITHUB_TOKEN | vault_sync.py |
| share.yml | dispatch only | — | 2 webhooks | grade.py, share.py |
| test-ticket.yml | dispatch only | — | DISCORD_WEBHOOK | agent.py --test-ticket |

GitHub cron on this repo fires irregularly. Chained work relies on `workflow_run` and self-dispatch (`maker15.yml` re-dispatches itself).

## 3. Frozen experiments and anything that can change judged output

| Experiment | Frozen inputs (file:line) | Judged output |
|---|---|---|
| 5m paper tickets (v18+ cohort) | `MODEL_FROZEN = True` agent.py:83 · `FROZEN_MODEL` agent.py:84 · `HUMAN_DELAY = 30` agent.py:63 · `WATCH_AT` agent.py:64 · `fill_check` agent.py:644 · `FEE_RATE = 0.095` agent.py:79 · `pnl_10` agent.py:747 · `EXP_MIN = 18` grade.py:49 · `bet_pnl`/`breakeven` grade.py:143-151 (uses each row's logged `fee_rate`) | `data/report.md`, screening 100 / research 300 |
| 15m Phase 1 (finished) | `backtest15.py` + `data/15m/PREREG.md` | `data/15m/report.md`. The 12-minute rule was refuted and Jacob confirmed it 2026-11-26. |
| Maker15 | `DECISION_S = 720` maker15.py:32 · AGREE signal copied, not imported (maker15.py:100) · `maker_fee`/`settle` maker15.py:160-167 · `data/maker15/PREREG.md` | `data/maker15/report.md` |

Changes that **would** alter judged output: any edit to the lines above, to `data/results.csv` or `data/tickets.csv` rows, or to the settlement readers (grade.py:83-108, agent.py:755-763). Display-only changes (v20, v21) are guarded by `test_v21_wording` (scoring source byte-identical).

## 4. Fee constants and locations

| Constant | Where | Applies to | Status |
|---|---|---|---|
| 0.095 | agent.py:79, grade.py:279, hq_agents.py:45, share.py:56, team_checks.py:118, ticket_card.py:234 (demo) | Polymarket US 5m, judged 5m cohort | **Live markets now read 0.11** (see `lab/fees/FEE_AUDIT.md`). Not changed: frozen. |
| 0.05 | agent.py:79 (intl venue branch, unused), grade.py:37 default | intl Polymarket (not used: venue `us`) | Historical only |
| 0.07 quadratic, round-up | backtest15.py:184, audit_maker15.py:29, hq_agents.py:46 | Kalshi taker | Kalshi provenance |
| 0.0175 | maker15.py:37, hq_agents.py:47 | Kalshi maker (only on listed series; KXBTC15M reads "quadratic", i.e. none) | Stress line only |

The fee is hard-coded in six places for the same 5m venue. That duplication is now covered by `lab/fees/fee_registry.py`, which becomes the single source for **new** research. The judged code keeps its own constants.

## 5. Market-resolution constants

- 5m Polymarket US: `settlementPx` 1 = Up, 0 = Down (grade.py:101-108, agent.py:755-763). Coinbase is a proxy for the live signal only and never overrides the official winner.
- Kalshi 15m: market `result`, BRTI 60s average. Phase 1 found the same winner as Polymarket US in all 696 matched windows.

## 6. Network dependencies

- `gateway.polymarket.us`: 5m quotes and settlement; Mirror.
- `external-api.kalshi.com`: maker15, backtest15, Mirror.
- `api.exchange.coinbase.com`: BTC candles.
- `gamma-api.polymarket.com` / `clob.polymarket.com` / `polymarket.com`: intl venue branch and grade fallback.
- `api.polymarket.us`: account watcher only; off.
- `api.github.com`: relay, checks, agents, vault.
- `generativelanguage.googleapis.com`: Gemini, free tier.
- Discord webhooks.

## 7. AI dependencies

- **Gemini** (`team.py:34`, `lab_sync.py:125`): free tier, daily caps `GEMINI_DAILY_CAP=150`, `LAB_GEMINI_DAILY=20`, stops on 429.
  - **The `GEMINI_API_KEY` secret is empty:** run 46506067106 logs `GEMINI_API_KEY:` blank. So `team.enabled()` is False and no opinion has ever been requested.
- **Claude**: `claude-fast.yml` via subscription OAuth token, relay cap 12/day.
- No OpenAI or Anthropic API keys; `team_checks.py` scans for them.

## 8. Secret and credential surfaces

- GitHub secrets (names only): DISCORD_WEBHOOK, DISCORD_TEAM_WEBHOOK, DISCORD_RESEARCH_WEBHOOK, GEMINI_API_KEY (empty), CLAUDE_CODE_OAUTH_TOKEN, plus the built-in GITHUB_TOKEN.
- `account_watch.py:28-29` reads POLYMARKET_KEY_ID / POLYMARKET_SECRET_KEY. Neither is referenced by any workflow, and the module is off. It would sign **GET only** (account_watch.py:50-51).
- `team_checks.py:148` scans the public repo for private keys, webhook URLs and API keys on every run.

## 9. Anything that could ever place an order

**None found.**
- Every `post(` in the repo targets a Discord webhook (agent.py:580-583, 843, 1080, 1098, 1177-1180; share.py:198; relay.py:133-154; hq_agents.py:759; team_checks.py:278), GitHub (relay.py), or Gemini (team.py:143).
- No order endpoint, no wallet and no private-key handling exists, apart from the dormant GET-only account signer.
- `team_checks.py:151` `ORDER_PATTERNS` fails the run if order code appears.
- `tests/test_safety.py` (added in this session) also asserts `LIVE_EXECUTION` is false and no order or VPN code exists.

## 10. Tests

- Most of the regression suite lives outside the repo, in the developer workspace.
- In CI today:
  - `hq_agents.py test` (13 planted-failure self-tests)
  - `maker15.py selftest`
  - `mirror15.py selftest`
- **Gap:** CI did not run the scoring and safety regression tests. This session adds `tests/` to the repo and runs it in team-checks.
- Five legacy workspace tests (`test_bot`, `test_e2e*`, `test_v3`, `test_v5`, `test_v8`) were already failing before the v21 change. They test retired versions.

## 11. Duplicated logic and dead paths

- The 5m fee constant appears 6×; see §4.
- `pnl` / `breakeven` exist in agent.py:747, grade.py:143-151, share.py:56 and team_checks.py:118.
- AGREE signal: copied on purpose into maker15.py:100, so later edits can't change the frozen test.
- Dead or dormant: `account_watch.py` (off), the intl-venue branch in agent.py (`VENUE != "us"`).

## 12. Acceptance

- File/line references: yes.
- Unexplained executable path: none.
- New schedule: none.
- Credential exposure: none (names only; no values read or printed).
