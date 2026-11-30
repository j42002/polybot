---
polybot_auto: true
updated: 2026-11-30 22:16 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 262 · first price-crossing slot: 5s 129, 10s 4, 20s 13, 30s 27, 45s 11, 60s 14, none 64
Crossed only after the 30s deadline (45/60s): 25 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 643 ms, worst 3913 ms
Picks right 152/262 · same 89 tickets at every delay: 5s -131.04 · 10s -133.05 · 20s -122.00 · 30s -109.40 · dropouts 5s→30s: 44 (right 27)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
