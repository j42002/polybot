---
polybot_auto: true
updated: 2026-12-27 07:03 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1099 · first price-crossing slot: 5s 544, 10s 70, 20s 101, 30s 102, 45s 58, 60s 36, none 188
Crossed only after the 30s deadline (45/60s): 94 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 731 ms, worst 8207 ms
Picks right 675/1098 · same 282 tickets at every delay: 5s -388.91 · 10s -395.29 · 20s -377.86 · 30s -290.09 · dropouts 5s→30s: 273 (right 186)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
