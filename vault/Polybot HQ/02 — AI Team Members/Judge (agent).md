---
polybot_auto: true
updated: 2026-11-29 08:39 UTC
tags: [agents, agents/implemented]
---
# 🟢 Judge

> [!abstract] 🟢 implemented · self-test passed
> Independent stats, calibration, simulated vs executable
> Folded in: Confidence Auditor, Profit Validator

## Latest findings
**Maker (15m)**: 81 fills / 125 posted · screening 81/100 fills
P&L -37.07 · **per posted order -0.30** (95% by 4-hour blocks: -1.10 to +0.56, 17 blocks)
Win of fills 57/81 = 70.4% (95% 60%-79%) vs break-even 74.3% · contract-weighted 65.3% vs 68.6%
Profit Validator: SIMULATED. Fills are a trade-through proxy (conservative on volume) but posted limits used stale quotes on some orders; queue position unknown. Not executable-verified.
**5-minute**: 54 simulated trades from 179 alerts · screening 54/100 · research 54/300
P&L -26.32 · per alert -0.147 · win 25/54 (34%-59%) vs break-even 48%
Profit Validator: SIMULATED quote availability at 30s; ask size units unverified. Not executable-verified.
Confidence Auditor (model estimate vs outcome, 1 check per round): 50-60%: won 217/383 (52%-62%) · 60-70%: won 206/313 (60%-71%) · 70-80%: won 154/203 (70%-81%) · 80-90%: won 117/129 (84%-95%)
Brier: model 0.2049 vs market 0.2127 on 988 rounds (lower = sharper; sharper is not profit)

## Links
- [[Specialist Agents]] · [[System Blueprint]] · [[Brain Overview]]

---
*Auto-generated from GitHub by `vault_sync.py`. Edits here are overwritten; write your own notes in a new file.*
