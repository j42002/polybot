---
polybot_auto: true
updated: 2026-12-26 07:11 UTC
tags: [agents, agents/implemented]
---
# 🟢 Titan

> [!abstract] 🟢 implemented · self-test passed
> Size availability, fill volume, quote freshness
> Folded in: Liquidity Intelligence

## Latest findings
5m: 30s ask size logged on 1083/1083 alerts · size >= $10 at 30s: 1028 yes / 55 no / 0 unknown. **Size units are not verified against the app, so 5m P&L is quote-availability only.**
Maker: through-volume / order size on fills: min 12x, median 21506x (volume never the constraint)
Maker quote freshness (from the read-only audit): recorded ask >5c from same-second prints on 93/226 orders; marketable at post 42/226

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
