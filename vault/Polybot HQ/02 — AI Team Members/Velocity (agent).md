---
polybot_auto: true
updated: 2026-12-07 09:44 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 482 · first price-crossing slot: 5s 263, 10s 13, 20s 32, 30s 48, 45s 16, 60s 20, none 90
Crossed only after the 30s deadline (45/60s): 36 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 685 ms, worst 3913 ms
Picks right 290/481 · same 126 tickets at every delay: 5s -196.87 · 10s -202.07 · 20s -186.77 · 30s -180.91 · dropouts 5s→30s: 93 (right 64)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
