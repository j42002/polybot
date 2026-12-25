---
polybot_auto: true
updated: 2026-12-25 07:37 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1050 · first price-crossing slot: 5s 530, 10s 66, 20s 87, 30s 97, 45s 54, 60s 35, none 181
Crossed only after the 30s deadline (45/60s): 89 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 732 ms, worst 8207 ms
Picks right 645/1049 · same 270 tickets at every delay: 5s -398.89 · 10s -405.27 · 20s -396.47 · 30s -308.52 · dropouts 5s→30s: 250 (right 171)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
