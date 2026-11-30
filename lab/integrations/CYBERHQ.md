# CyberHQ widgets: read-only, one source

Every panel reads **one file**: `data/system/status.json` on main.
- Public raw URL for the Rainmeter WebParser: `https://raw.githubusercontent.com/j42002/polybot/main/data/system/status.json`
- No token is needed: the repo is public. Never put a token, webhook or key in a Rainmeter skin, config or log.
- Nothing on the desktop calculates results. If a number looks wrong, the fix goes in `lab/status_build.py`, not in the skin.

| Panel | JSON path | Display |
|---|---|---|
| Mode banner | `mode`, `live_execution` | `PAPER ONLY · LIVE DISABLED` (yellow if anything else) |
| 5m test | `experiments.five_min.trades`, `.pnl_after_fees`, `.ci95_per_trade`, `.win_rate`, `.breakeven` | `89/100 · −109.40 · 43% vs 46%` |
| Maker test | `experiments.maker15.fills`, `.verdict` | `112 fills · FAILED` |
| Strategy #1 | `strategy1.state` | `awaiting trend definition` / `collecting N` |
| Agents | `agents.green`, `agents.total` | `13/13` (red below total) |
| Tests | `tests.state`, `tests.passed`, `tests.failed` | `PASS 38` |
| Gemini | `gemini.state` | `NO_KEY` / `ACTIVE` |
| Data freshness | `freshness.*.state` | one dot per feed, yellow on STALE |
| Fees | `fees.judged_5m`, `fees.observed_5m` | `judged 0.095 · live 0.11` |
| Decisions | `owner_decisions[].id` | count + ids |
| Claude next | `next_task` | task id |

Refresh: every 10 minutes is plenty. The file changes when team-checks or vault sync runs.
