---
polybot_auto: true
updated: 2026-12-08 11:49 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 520 · first price-crossing slot: 5s 280, 10s 15, 20s 35, 30s 51, 45s 19, 60s 22, none 98
Crossed only after the 30s deadline (45/60s): 41 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 688 ms, worst 3913 ms
Picks right 313/519 · same 139 tickets at every delay: 5s -197.49 · 10s -202.55 · 20s -187.25 · 30s -163.20 · dropouts 5s→30s: 101 (right 71)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
