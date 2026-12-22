---
polybot_auto: true
updated: 2026-12-22 07:30 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 935 · first price-crossing slot: 5s 470, 10s 57, 20s 66, 30s 96, 45s 47, 60s 32, none 167
Crossed only after the 30s deadline (45/60s): 79 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 731 ms, worst 8207 ms
Picks right 572/934 · same 246 tickets at every delay: 5s -389.78 · 10s -396.64 · 20s -382.76 · 30s -294.81 · dropouts 5s→30s: 219 (right 148)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
