---
polybot_auto: true
updated: 2026-12-05 08:57 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 403 · first price-crossing slot: 5s 205, 10s 10, 20s 27, 30s 44, 45s 16, 60s 19, none 82
Crossed only after the 30s deadline (45/60s): 35 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 669 ms, worst 3913 ms
Picks right 241/403 · same 117 tickets at every delay: 5s -168.84 · 10s -174.08 · 20s -163.70 · 30s -157.26 · dropouts 5s→30s: 81 (right 56)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
