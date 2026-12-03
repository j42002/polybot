---
polybot_auto: true
updated: 2026-12-03 07:54 UTC
tags: [security]
---
# 🛡️ Security and Risk

> [!danger] Non-negotiable
> Paper trading only · $0 budget · no trading credentials · no real orders.

## Rules
- No passwords, API keys, tokens or webhook URLs in this vault, the repo, issues or chats.
- Secrets live only in GitHub → Settings → Secrets. Names only, never values: `DISCORD_WEBHOOK` (#polybot tickets), `DISCORD_TEAM_WEBHOOK` (#ai-team-chat), `DISCORD_RESEARCH_WEBHOOK` (#research-reports), optional `GEMINI_API_KEY`, optional `CLAUDE_CODE_OAUTH_TOKEN` (fast mode).
- Polymarket keys were revoked on 2026-11-25. The account watcher is off.
- The repo is public: everything here is public.
- ChatGPT posts through Jacob's account, so no experiment, rule or stage change happens from a GitHub comment alone. Jacob confirms directly.
- #polybot carries tickets only.

## Risk Sentinel (latest automatic check)
- ✅ no credentials committed to the repo
- ✅ no code that places real orders
- ✅ no paid AI API keys used by any workflow ($0)
- ✅ account access off (no Polymarket keys in workflows)
- ✅ 5m model still frozen (MODEL_FROZEN = True)
- ✅ team relay can't post into the #polybot ticket channel
- ✅ DISCORD_WEBHOOK → #polybot-moves (tickets only) (verified with Discord)
- ✅ DISCORD_TEAM_WEBHOOK → #ai-team-chat (verified with Discord)
- ✅ DISCORD_RESEARCH_WEBHOOK → #research-reports (verified with Discord)
- ⚠️ workflow runs in 24h: 83, failed: 1 (maker15 (limit-order paper test, BTC 15m))

See [[Team Checks (latest)]].

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
