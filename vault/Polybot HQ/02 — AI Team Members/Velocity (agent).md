---
polybot_auto: true
updated: 2027-01-01 08:05 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1227 · first price-crossing slot: 5s 583, 10s 80, 20s 133, 30s 107, 45s 66, 60s 41, none 217
Crossed only after the 30s deadline (45/60s): 107 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 730 ms, worst 8207 ms
Picks right 745/1225 · same 324 tickets at every delay: 5s -455.45 · 10s -465.29 · 20s -452.06 · 30s -364.87 · dropouts 5s→30s: 319 (right 214)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
