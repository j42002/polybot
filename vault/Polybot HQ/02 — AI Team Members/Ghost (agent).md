---
polybot_auto: true
updated: 2026-12-02 16:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Ghost

> [!abstract] 🟢 implemented · self-test passed
> Anomalies and missing data in public feeds
> Folded in: Market Stability Monitor (data)

## Latest findings
5m checks with no market quote: 234/9501 (2.5%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 1/8350
Coinbase proxy disagrees with the official settlement: 70/1893 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 7/182
Maker: stale recorded quotes 85/205 (see Titan)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
