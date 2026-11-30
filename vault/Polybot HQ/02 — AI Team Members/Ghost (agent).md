---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [agents, agents/implemented]
---
# 🟢 Ghost

> [!abstract] 🟢 implemented · self-test passed
> Anomalies and missing data in public feeds
> Folded in: Market Stability Monitor (data)

## Latest findings
5m checks with no market quote: 158/6425 (2.5%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 0/5699
Coinbase proxy disagrees with the official settlement: 53/1279 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 6/123
Maker: stale recorded quotes 57/153 (see Titan)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
