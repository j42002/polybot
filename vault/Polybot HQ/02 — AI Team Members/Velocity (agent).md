---
polybot_auto: true
updated: 2026-12-13 14:22 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 697 · first price-crossing slot: 5s 371, 10s 24, 20s 44, 30s 73, 45s 33, 60s 31, none 121
Crossed only after the 30s deadline (45/60s): 64 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 705 ms, worst 3913 ms
Picks right 427/696 · same 185 tickets at every delay: 5s -152.76 · 10s -158.89 · 20s -152.34 · 30s -96.22 · dropouts 5s→30s: 141 (right 95)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
