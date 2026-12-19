---
polybot_auto: true
updated: 2026-12-19 06:06 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 825 · first price-crossing slot: 5s 414, 10s 40, 20s 60, 30s 94, 45s 43, 60s 32, none 142
Crossed only after the 30s deadline (45/60s): 75 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 728 ms, worst 8207 ms
Picks right 509/824 · same 217 tickets at every delay: 5s -262.43 · 10s -270.00 · 20s -263.54 · 30s -194.41 · dropouts 5s→30s: 194 (right 136)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
