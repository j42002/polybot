---
polybot_auto: true
updated: 2026-12-04 01:58 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 350 · first price-crossing slot: 5s 172, 10s 10, 20s 20, 30s 41, 45s 15, 60s 16, none 76
Crossed only after the 30s deadline (45/60s): 31 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 662 ms, worst 3913 ms
Picks right 207/350 · same 107 tickets at every delay: 5s -176.95 · 10s -179.04 · 20s -164.46 · 30s -151.63 · dropouts 5s→30s: 71 (right 46)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
