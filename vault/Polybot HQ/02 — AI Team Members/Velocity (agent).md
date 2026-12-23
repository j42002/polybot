---
polybot_auto: true
updated: 2026-12-23 07:07 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 962 · first price-crossing slot: 5s 482, 10s 63, 20s 70, 30s 96, 45s 47, 60s 32, none 172
Crossed only after the 30s deadline (45/60s): 79 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 734 ms, worst 8207 ms
Picks right 588/960 · same 251 tickets at every delay: 5s -415.32 · 10s -422.36 · 20s -402.34 · 30s -314.39 · dropouts 5s→30s: 228 (right 155)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
