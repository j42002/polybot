---
polybot_auto: true
updated: 2026-12-10 15:18 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 605 · first price-crossing slot: 5s 334, 10s 20, 20s 37, 30s 59, 45s 24, 60s 25, none 106
Crossed only after the 30s deadline (45/60s): 49 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 700 ms, worst 3913 ms
Picks right 370/604 · same 155 tickets at every delay: 5s -218.17 · 10s -225.96 · 20s -213.28 · 30s -179.11 · dropouts 5s→30s: 116 (right 81)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
