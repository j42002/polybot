---
polybot_auto: true
updated: 2026-12-01 17:17 UTC
tags: [agents, agents/implemented]
---
# 🟢 Titan

> [!abstract] 🟢 implemented · self-test passed
> Size availability, fill volume, quote freshness
> Folded in: Liquidity Intelligence

## Latest findings
5m: 30s ask size logged on 284/284 alerts · size >= $10 at 30s: 252 yes / 32 no / 0 unknown. **Size units are not verified against the app, so 5m P&L is quote-availability only.**
Maker: through-volume / order size on fills: min 12x, median 19701x (volume never the constraint)
Maker quote freshness (from the read-only audit): recorded ask >5c from same-second prints on 72/178 orders; marketable at post 31/178

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
