---
polybot_auto: true
updated: 2026-12-12 15:33 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 666 · first price-crossing slot: 5s 364, 10s 22, 20s 42, 30s 64, 45s 31, 60s 28, none 115
Crossed only after the 30s deadline (45/60s): 59 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 701 ms, worst 3913 ms
Picks right 407/664 · same 174 tickets at every delay: 5s -195.28 · 10s -201.41 · 20s -193.01 · 30s -156.12 · dropouts 5s→30s: 128 (right 90)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
