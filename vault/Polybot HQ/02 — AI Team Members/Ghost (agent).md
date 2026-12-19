---
polybot_auto: true
updated: 2026-12-19 06:06 UTC
tags: [agents, agents/implemented]
---
# 🟢 Ghost

> [!abstract] 🟢 implemented · self-test passed
> Anomalies and missing data in public feeds
> Folded in: Market Stability Monitor (data)

## Latest findings
5m checks with no market quote: 1964/30865 (6.4%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 6/25975
Coinbase proxy disagrees with the official settlement: 126/6006 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 21/601
Maker: stale recorded quotes 93/226 (see Titan)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
