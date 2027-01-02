---
polybot_auto: true
updated: 2027-01-02 07:41 UTC
tags: [agents, agents/implemented]
---
# 🟢 Ghost

> [!abstract] 🟢 implemented · self-test passed
> Anomalies and missing data in public feeds
> Folded in: Market Stability Monitor (data)

## Latest findings
5m checks with no market quote: 6044/49025 (12.3%)
Up+Down asks outside 0.95-1.15 (broken or stale book): 7/38645
Coinbase proxy disagrees with the official settlement: 199/9519 rounds (proxy only; official winner is used for scoring)
Runs whose longest BTC price gap exceeded 10s: 45/955
Maker: stale recorded quotes 93/226 (see Titan)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
