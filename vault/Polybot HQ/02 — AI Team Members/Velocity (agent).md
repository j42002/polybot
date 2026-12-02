---
polybot_auto: true
updated: 2026-12-02 22:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 318 · first price-crossing slot: 5s 159, 10s 9, 20s 16, 30s 33, 45s 14, 60s 15, none 72
Crossed only after the 30s deadline (45/60s): 29 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 658 ms, worst 3913 ms
Picks right 191/318 · same 101 tickets at every delay: 5s -154.66 · 10s -156.64 · 20s -151.39 · 30s -138.56 · dropouts 5s→30s: 58 (right 38)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
