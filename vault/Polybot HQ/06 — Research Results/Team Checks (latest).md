---
polybot_auto: true
updated: 2026-12-26 07:11 UTC
tags: [results, checks]
---
# 🧮 Team Checks (latest)

# Team checks · 2026-12-26 07:11 UTC

Deterministic Python checks, $0, read-only.

## 🟡 Data Auditor

- ✅ 5m rounds observed in the last 24h: 272/288 (94%)
- ✅ duplicate checkpoint rows (v18+): 0
- ⚠️ checks with no market quote (24h): 129/1318
- ✅ rows with unreadable timestamps: 0
- ✅ close samples with gaps (>6s hole or <20 samples): 176/8560
- ⚠️ alerts that failed delivery (v18+): 27/1110
- ⚠️ loop stalls >5s (last runs): 5 · longest BTC price gap 10.9s
- ✅ 15m backtest settlement mismatches: 0/6456
- ✅ 15m markets without a usable candle: 0/6456

## 🟢 Quant Analyst

- 5m experiment: 274 simulated trades, win rate 42% (95% range 36%–48%) vs break-even 46% → can't tell yet: break-even is inside the range
- 5m paper P&L after fees: -290.08 at $10/trade · progress 274/300 separate rounds
- 15m Phase 1 primary row (exploratory): | 2022 | 78.1% | 80.9% | -632.13 | -0.313 (-0.713 to +0.088) | -3.85 | -768.38 | 4 |
- Reminder: historical results are exploratory; only the forward test can confirm. Secondary rules carry multiple-testing risk.

## 🟢 Risk Sentinel

- ✅ no credentials committed to the repo
- ✅ no code that places real orders
- ✅ no paid AI API keys used by any workflow ($0)
- ✅ account access off (no Polymarket keys in workflows)
- ✅ 5m model still frozen (MODEL_FROZEN = True)
- ✅ team relay can't post into the #polybot ticket channel
- ✅ DISCORD_WEBHOOK → #polybot-moves (tickets only) (verified with Discord)
- ✅ DISCORD_TEAM_WEBHOOK → #ai-team-chat (verified with Discord)
- ✅ DISCORD_RESEARCH_WEBHOOK → #research-reports (verified with Discord)
- ✅ workflow runs in 24h: 49, failed: 0

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
