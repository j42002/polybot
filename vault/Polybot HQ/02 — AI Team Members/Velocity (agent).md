---
polybot_auto: true
updated: 2026-12-30 07:50 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1158 · first price-crossing slot: 5s 563, 10s 74, 20s 114, 30s 106, 45s 64, 60s 37, none 200
Crossed only after the 30s deadline (45/60s): 101 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 732 ms, worst 8207 ms
Picks right 708/1157 · same 301 tickets at every delay: 5s -410.60 · 10s -417.22 · 20s -404.74 · 30s -319.30 · dropouts 5s→30s: 294 (right 200)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
