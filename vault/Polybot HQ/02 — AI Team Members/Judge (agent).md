---
polybot_auto: true
updated: 2026-11-30 09:45 UTC
tags: [agents, agents/implemented]
---
# 🟢 Judge

> [!abstract] 🟢 implemented · self-test passed
> Independent stats, calibration, simulated vs executable
> Folded in: Confidence Auditor, Profit Validator

## Latest findings
**Maker (15m)**: 105 fills / 162 posted · screening 105/100 fills
P&L -8.67 · **per posted order -0.05** (95% by 4-hour blocks: -0.79 to +0.68, 24 blocks)
Win of fills 78/105 = 74.3% (95% 65%-82%) vs break-even 75.1% · contract-weighted 69.0% vs 69.6%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 79 simulated trades from 232 alerts · screening 79/100 · research 79/300
P&L -86.38 · per alert -0.372 · win 34/79 (33%-54%) vs break-even 46%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 265/489 (50%-59%) · 60-70%: won 268/402 (62%-71%) · 70-80%: won 194/253 (71%-81%) · 80-90%: won 158/174 (86%-94%)
Brier: model 0.2026 vs market 0.2100 on 1253 rounds (lower = sharper; sharper is not profit)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
