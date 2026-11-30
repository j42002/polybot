---
polybot_auto: true
updated: 2026-11-30 22:17 UTC
tags: [agents, agents/implemented]
---
# 🟢 Judge

> [!abstract] 🟢 implemented · self-test passed
> Independent stats, calibration, simulated vs executable
> Folded in: Confidence Auditor, Profit Validator

## Latest findings
**Maker (15m)**: 112 fills / 172 posted · screening 112/100 fills
P&L -2.92 · **per posted order -0.02** (95% by 4-hour blocks: -0.72 to +0.69, 26 blocks)
Win of fills 83/112 = 74.1% (95% 65%-81%) vs break-even 74.8% · contract-weighted 69.2% vs 69.3%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 89 simulated trades from 262 alerts · screening 89/100 · research 89/300
P&L -109.40 · per alert -0.418 · win 38/89 (33%-53%) vs break-even 46%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 298/544 (51%-59%) · 60-70%: won 297/454 (61%-70%) · 70-80%: won 222/283 (73%-83%) · 80-90%: won 170/186 (86%-95%)
Brier: model 0.2024 vs market 0.2089 on 1388 rounds (lower = sharper; sharper is not profit)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
