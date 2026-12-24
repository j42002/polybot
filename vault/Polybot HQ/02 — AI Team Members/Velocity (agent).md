---
polybot_auto: true
updated: 2026-12-24 07:20 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 996 · first price-crossing slot: 5s 503, 10s 64, 20s 74, 30s 97, 45s 49, 60s 34, none 175
Crossed only after the 30s deadline (45/60s): 83 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 734 ms, worst 8207 ms
Picks right 607/995 · same 258 tickets at every delay: 5s -442.38 · 10s -448.78 · 20s -430.25 · 30s -342.30 · dropouts 5s→30s: 235 (right 159)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
