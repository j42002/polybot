---
polybot_auto: true
updated: 2026-12-06 08:46 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 446 · first price-crossing slot: 5s 238, 10s 12, 20s 29, 30s 45, 45s 16, 60s 20, none 86
Crossed only after the 30s deadline (45/60s): 36 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 680 ms, worst 3913 ms
Picks right 266/445 · same 122 tickets at every delay: 5s -179.69 · 10s -184.89 · 20s -169.64 · 30s -163.64 · dropouts 5s→30s: 86 (right 59)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
