---
polybot_auto: true
updated: 2026-11-29 08:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Ghost

> [!abstract] 🟢 implemented · self-test passed
> Anomalies and missing data in public feeds
> Folded in: Market Stability Monitor (data)

## Latest findings
5m checks with no market quote: 110/5015 (2.2%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 0/4481
Coinbase proxy disagrees with the official settlement: 39/997 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 6/96
Maker: stale recorded quotes 45/125 (see Titan)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
