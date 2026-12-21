---
polybot_auto: true
updated: 2026-12-21 07:09 UTC
tags: [agents, agents/implemented]
---
# 🟢 Velocity

> [!abstract] 🟢 implemented · self-test passed
> Latency, quote lifetime, 30s deadline consistency
> Folded in: Expiration Guard

## Latest findings
Delivered alerts watched: 893 · first price-crossing slot: 5s 454, 10s 48, 20s 63, 30s 95, 45s 46, 60s 32, none 155
Crossed only after the 30s deadline (45/60s): 78 · of those scored EXPIRED at 30s despite a 30s ask under the cap: **0** (must be 0)
30s check lateness: worst +0.94s (trusted up to +3s) · rows with no 30s check: 0
Discord delivery: median 728 ms, worst 8207 ms
Picks right 551/892 · same 233 tickets at every delay: 5s -310.06 · 10s -315.70 · 20s -301.82 · 30s -216.18 · dropouts 5s→30s: 206 (right 141)
v20 (Nov 27): the card now says CLOSED at 30s; later checks are kept as diagnostics and no longer edit the card.
v21 (Nov 28): wording only: 'model estimate' instead of 'win chance', no buy-now language, paper window close time on the card.

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
