---
polybot_auto: true
updated: 2026-12-14 15:32 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 726 · first price-crossing slot: 5s 377, 10s 29, 20s 46, 30s 82, 45s 35, 60s 31, none 126
Crossed only after the 30s deadline (45/60s): 66 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 708 ms, worst 3913 ms
Picks right 443/725 · same 192 tickets at every delay: 5s -182.37 · 10s -188.52 · 20s -182.11 · 30s -126.18 · dropouts 5s→30s: 157 (right 107)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
