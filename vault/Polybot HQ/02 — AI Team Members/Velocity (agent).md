---
polybot_auto: true
updated: 2026-12-29 08:10 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 1135 · first price-crossing slot: 5s 555, 10s 73, 20s 112, 30s 105, 45s 61, 60s 36, none 193
Crossed only after the 30s deadline (45/60s): 97 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 732 ms, worst 8207 ms
Picks right 694/1133 · same 290 tickets at every delay: 5s -427.90 · 10s -434.52 · 20s -417.15 · 30s -329.49 · dropouts 5s→30s: 289 (right 197)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
