---
polybot_auto: true
updated: 2026-12-26 07:11 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1083 · first price-crossing slot: 5s 542, 10s 69, 20s 97, 30s 101, 45s 55, 60s 36, none 183
Crossed only after the 30s deadline (45/60s): 91 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 731 ms, worst 8207 ms
Picks right 668/1082 · same 274 tickets at every delay: 5s -378.63 · 10s -385.01 · 20s -378.06 · 30s -290.08 · dropouts 5s→30s: 267 (right 182)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
