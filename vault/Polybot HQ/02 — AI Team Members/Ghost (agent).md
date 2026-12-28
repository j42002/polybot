---
polybot_auto: true
updated: 2026-12-28 07:59 UTC
tags: [agents, agents/implemented]
---
# 🟢 Ghost

> [!abstract] 🟢 implemented · self-test passed
> Anomalies and missing data in public feeds
> Folded in: Market Stability Monitor (data)

## Latest findings
5m checks with no market quote: 4309/42549 (10.1%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 7/34465
Coinbase proxy disagrees with the official settlement: 169/8263 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 35/830
Maker: stale recorded quotes 93/226 (see Titan)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
