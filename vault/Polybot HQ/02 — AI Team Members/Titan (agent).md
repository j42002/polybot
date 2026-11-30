---
polybot_auto: true
updated: 2026-11-30 22:16 UTC
tags: [agents, agents/implemented]
---
# 🟢 Titan

> [!abstract] 🟢 implemented · self-test passed
> Size availability, fill volume, quote freshness
> Folded in: Liquidity Intelligence

## Latest findings
5m: 30s ask size logged on 262/262 alerts · size >= $10 at 30s: 235 yes / 27 no / 0 unknown. **Size units are not verified against the app, so 5m P&L is quote-availability only.**
Maker: through-volume / order size on fills: min 12x, median 16754x (volume never the constraint)
Maker quote freshness (from the read-only audit): recorded ask >5c from same-second prints on 65/169 orders; marketable at post 27/169

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
