---
polybot_auto: true
updated: 2026-12-01 17:17 UTC
tags: [agents, agents/implemented]
---
# 🟢 Judge

> [!abstract] 🟢 implemented · self-test passed
> Independent stats, calibration, simulated vs executable
> Folded in: Confidence Auditor, Profit Validator

## Latest findings
**Maker (15m)**: 124 fills / 187 posted · screening 124/100 fills
P&L -18.17 · **per posted order -0.10** (95% by 4-hour blocks: -0.79 to +0.62, 30 blocks)
Win of fills 91/124 = 73.4% (95% 65%-80%) vs break-even 75.4% · contract-weighted 69.0% vs 70.1%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 94 simulated trades from 284 alerts · screening 94/100 · research 94/300
P&L -109.39 · per alert -0.385 · win 40/94 (33%-53%) vs break-even 45%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 338/615 (51%-59%) · 60-70%: won 348/526 (62%-70%) · 70-80%: won 247/317 (73%-82%) · 80-90%: won 205/226 (86%-94%)
Brier: model 0.2027 vs market 0.2084 on 1594 rounds (lower = sharper; sharper is not profit)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
