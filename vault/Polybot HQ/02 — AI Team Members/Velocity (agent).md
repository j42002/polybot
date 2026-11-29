---
polybot_auto: true
updated: 2026-11-29 08:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 179 · first price-crossing slot: 5s 105, 10s 2, 20s 7, 30s 11, 45s 8, 60s 10, none 36
Crossed only after the 30s deadline (45/60s): 18 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 635 ms, worst 3913 ms
Picks right 109/179 · same 54 tickets at every delay: 5s -34.35 · 10s -36.51 · 20s -24.04 · 30s -26.32 · dropouts 5s→30s: 20 (right 15)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
