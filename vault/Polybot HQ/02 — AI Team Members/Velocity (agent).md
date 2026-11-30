---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 232 · first price-crossing slot: 5s 120, 10s 3, 20s 10, 30s 20, 45s 9, 60s 12, none 58
Crossed only after the 30s deadline (45/60s): 21 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 648 ms, worst 3913 ms
Picks right 136/232 · same 79 tickets at every delay: 5s -110.92 · 10s -112.97 · 20s -101.85 · 30s -86.38 · dropouts 5s→30s: 33 (right 23)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
