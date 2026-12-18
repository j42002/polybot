---
polybot_auto: true
updated: 2026-12-18 06:28 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 811 · first price-crossing slot: 5s 406, 10s 40, 20s 58, 30s 94, 45s 41, 60s 32, none 140
Crossed only after the 30s deadline (45/60s): 73 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 726 ms, worst 8207 ms
Picks right 499/810 · same 213 tickets at every delay: 5s -246.42 · 10s -252.59 · 20s -246.13 · 30s -177.00 · dropouts 5s→30s: 192 (right 134)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
