---
polybot_auto: true
updated: 2026-12-01 17:17 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 284 · first price-crossing slot: 5s 140, 10s 8, 20s 14, 30s 28, 45s 11, 60s 15, none 68
Crossed only after the 30s deadline (45/60s): 26 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 648 ms, worst 3913 ms
Picks right 168/284 · same 94 tickets at every delay: 5s -128.45 · 10s -130.46 · 20s -122.58 · 30s -109.39 · dropouts 5s→30s: 50 (right 31)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
