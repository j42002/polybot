---
polybot_auto: true
updated: 2026-12-15 20:14 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 751 · first price-crossing slot: 5s 384, 10s 32, 20s 49, 30s 90, 45s 37, 60s 31, none 128
Crossed only after the 30s deadline (45/60s): 68 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 713 ms, worst 3913 ms
Picks right 462/750 · same 196 tickets at every delay: 5s -181.91 · 10s -188.10 · 20s -181.69 · 30s -125.73 · dropouts 5s→30s: 171 (right 120)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
