---
polybot_auto: true
updated: 2026-12-11 16:19 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 640 · first price-crossing slot: 5s 356, 10s 21, 20s 38, 30s 63, 45s 26, 60s 27, none 109
Crossed only after the 30s deadline (45/60s): 53 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.90s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 702 ms, worst 3913 ms
Picks right 392/639 · same 162 tickets at every delay: 5s -200.27 · 10s -208.06 · 20s -198.73 · 30s -164.66 · dropouts 5s→30s: 122 (right 86)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
