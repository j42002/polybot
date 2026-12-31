---
polybot_auto: true
updated: 2026-12-31 07:54 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1193 · first price-crossing slot: 5s 576, 10s 77, 20s 125, 30s 106, 45s 64, 60s 37, none 208
Crossed only after the 30s deadline (45/60s): 101 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 731 ms, worst 8207 ms
Picks right 728/1192 · same 309 tickets at every delay: 5s -427.28 · 10s -435.72 · 20s -423.48 · 30s -335.59 · dropouts 5s→30s: 308 (right 208)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
