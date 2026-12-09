---
polybot_auto: true
updated: 2026-12-09 12:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 552 · first price-crossing slot: 5s 297, 10s 18, 20s 37, 30s 54, 45s 20, 60s 23, none 103
Crossed only after the 30s deadline (45/60s): 43 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 695 ms, worst 3913 ms
Picks right 336/551 · same 146 tickets at every delay: 5s -204.43 · 10s -210.89 · 20s -196.83 · 30s -167.23 · dropouts 5s→30s: 109 (right 77)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
